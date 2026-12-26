"""The daily job completes its own history: late benchmarks, closed days, missing records, index changes."""

import os
import tempfile
import unittest
from unittest import mock

import pandas as pd

import history_check
import market_data
import paper_trading
import strategy_lab
import universe_history
from errors import DataIntegrityError, EmptyDataError
from trading_calendar import market_days


class FakeData:
    """The two fields of LabData that decide which days are written."""

    def __init__(self, last_day, newest_stock_day):
        self.days = market_days("2026-10-01", last_day)
        self.later_days = market_days(pd.Timestamp(last_day) + pd.Timedelta(days=1), newest_stock_day)


def _closes(days):
    return pd.Series(100.0, index=pd.DatetimeIndex(days))


def _iso(days):
    return [day.strftime("%Y-%m-%d") for day in days]


class CompleteDaysTest(unittest.TestCase):
    def test_a_bar_on_a_closed_day_is_ignored(self):
        spy = _closes(["2026-11-24", "2026-11-25", "2026-11-26", "2026-11-27"])      # the 26th was Thanksgiving
        days = strategy_lab.complete_days({"SPY": spy, "RSP": spy})
        self.assertEqual(_iso(days), ["2026-11-24", "2026-11-25", "2026-11-27"])

    def test_days_end_where_the_last_benchmark_ends(self):
        spy = _closes(["2026-12-18", "2026-12-21", "2026-12-22"])
        days = strategy_lab.complete_days({"SPY": spy, "RSP": spy.iloc[:-1]})
        self.assertEqual(_iso(days), ["2026-12-18", "2026-12-21"])

    def test_as_of_hides_every_later_day(self):
        spy = _closes(["2026-12-18", "2026-12-21", "2026-12-22"])
        days = strategy_lab.complete_days({"SPY": spy, "RSP": spy}, as_of=pd.Timestamp("2026-12-18"))
        self.assertEqual(_iso(days), ["2026-12-18"])


class DaysToRecordTest(unittest.TestCase):
    def setUp(self):
        self.recorded = [day for day in _iso(market_days("2026-11-09", "2026-12-21"))
                         if day not in ("2026-11-10", "2026-12-15", "2026-12-16", "2026-12-17")]

    def test_every_missing_day_is_written_oldest_first(self):
        days = paper_trading.days_to_record(FakeData("2026-12-24", "2026-12-24"), self.recorded)
        self.assertEqual(_iso(days), ["2026-11-10", "2026-12-15", "2026-12-16", "2026-12-17",
                                      "2026-12-22", "2026-12-23", "2026-12-24"])

    def test_a_rerun_replaces_only_the_newest_day(self):
        recorded = _iso(market_days("2026-11-09", "2026-12-24"))
        days = paper_trading.days_to_record(FakeData("2026-12-24", "2026-12-24"), recorded)
        self.assertEqual(_iso(days), ["2026-12-24"])

    def test_nothing_is_rewritten_while_spy_is_one_day_late(self):
        recorded = _iso(market_days("2026-11-09", "2026-12-21"))
        late = FakeData("2026-12-21", "2026-12-22")
        self.assertEqual(paper_trading.days_to_record(late, recorded), [])
        paper_trading.check_benchmarks(late)                                # one day late: waits, no error

    def test_a_benchmark_that_is_two_days_late_stops_the_job(self):
        with self.assertRaisesRegex(EmptyDataError, "2026-12-22, 2026-12-23"):
            paper_trading.check_benchmarks(FakeData("2026-12-21", "2026-12-23"))


class RecordCurrentSp500Test(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.path = os.path.join(self.tmp.name, "sp500_history.csv")
        self.members = [f"T{k:03d}" for k in range(500)]
        pd.DataFrame({"date": ["2026-08-18"], "tickers": [",".join(self.members)]}).to_csv(self.path, index=False)
        patcher = mock.patch.object(universe_history, "HISTORY_PATH", self.path)
        patcher.start()
        self.addCleanup(patcher.stop)

    def _record(self, members, now):
        with mock.patch.object(universe_history, "_wiki_symbols", return_value=members):
            universe_history.record_current_sp500(pd.Timestamp(now, tz="UTC"))
        return universe_history.sp500_snapshots()

    def test_a_change_is_dated_by_the_last_closed_session_and_keeps_older_rows(self):
        snapshots = self._record(self.members[1:] + ["NEW"], "2026-12-23 01:40")       # still Dec 22 in New York
        self.assertEqual(_iso(snapshots.index), ["2026-08-18", "2026-12-22"])
        self.assertEqual(snapshots["tickers"].iloc[0], frozenset(self.members))
        self.assertIn("NEW", snapshots["tickers"].iloc[1])
        self.assertNotIn("T000", snapshots["tickers"].iloc[1])

    def test_an_unchanged_index_adds_nothing_and_a_rerun_replaces_the_day(self):
        self.assertEqual(len(self._record(self.members, "2026-12-23 01:40")), 1)
        self._record(self.members[1:], "2026-12-23 01:40")
        snapshots = self._record(self.members[2:], "2026-12-23 03:00")
        self.assertEqual(_iso(snapshots.index), ["2026-08-18", "2026-12-22"])
        self.assertEqual(len(snapshots["tickers"].iloc[1]), 498)

    def test_a_broken_page_is_refused(self):
        with self.assertRaises(DataIntegrityError):
            self._record(self.members[:50], "2026-12-23 01:40")


class HistoryCheckTest(unittest.TestCase):
    def test_missing_records_ignore_closed_days(self):
        recorded = ["2026-11-24", "2026-11-25", "2026-11-30"]
        self.assertEqual(history_check.missing_records(recorded), ["2026-11-27"])

    def test_days_behind_counts_closed_sessions_only(self):
        during_the_session = pd.Timestamp("2026-12-24 16:00", tz="UTC")
        self.assertEqual(history_check.days_behind(["2026-12-22"], during_the_session), ["2026-12-23"])
        self.assertEqual(history_check.days_behind(["2026-12-24"], pd.Timestamp("2026-12-26 06:00", tz="UTC")), [])

    def test_price_gaps_are_holes_not_listings_or_delistings(self):
        days = market_days("2026-12-14", "2026-12-24")
        frames = {"FULL": pd.DataFrame(index=days), "LISTED": pd.DataFrame(index=days[3:]),
                  "DELISTED": pd.DataFrame(index=days[:3]), "HOLE": pd.DataFrame(index=days.delete(4))}
        self.assertEqual(history_check.price_gaps(frames, days[0], days[-1]), {"HOLE": ["2026-12-18"]})


class RefreshAfterTheCloseTest(unittest.TestCase):
    def test_a_download_before_the_close_is_stale_after_it_on_the_same_utc_date(self):
        before, after = pd.Timestamp("2026-12-18 00:57", tz="UTC"), pd.Timestamp("2026-12-18 23:38", tz="UTC")
        self.assertEqual(before.date(), after.date())
        self.assertLess(market_data.last_settled_day(before), market_data.last_settled_day(after))


if __name__ == "__main__":
    unittest.main()
