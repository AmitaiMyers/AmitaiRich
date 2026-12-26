"""RankedStrategy: buys only on rebalance days, top-N, eligible, filtered; exits wired into the engine."""

import unittest
from dataclasses import replace

import numpy as np
import pandas as pd

import factors
import strategy_lab
from algo_versions import Version
from engine import EngineConfig, run_engine
from tests.synthetic import make_universe
from trading_calendar import market_days


class FakeLabData:
    """The slice of LabData that RankedStrategy reads, built from synthetic prices."""

    def __init__(self, last_day=None):
        frames = make_universe(12, seed=21, n_bars=800)
        if last_day is not None:
            frames = {t: f[f.index <= last_day] for t, f in frames.items()}
        frames["SPY"] = frames.pop("T00")
        self.frames = frames
        self.panel = factors.Panel(frames)
        self.eligible = self.panel.close.notna().copy()
        self.eligible["SPY"] = False
        self.eligible.loc[:, "T05"] = False                      # never a member
        self.market_up = factors.market_uptrend(self.panel)
        self.stock_frames = {t: f for t, f in frames.items() if t != "SPY"}

    def factor(self, name):
        return factors.FACTORS[name].compute(self.panel)


VERSION = Version("t", "test", weights={"mom_6m": 1.0, "trend_200": 1.0}, filters={"stock_above_ma": 200},
                  exits={"ma_break": 200, "rank_drop": True}, rebalance="monthly", max_positions=3)


class RankedStrategyTest(unittest.TestCase):
    def setUp(self):
        self.data = FakeLabData()
        self.strategy = strategy_lab.RankedStrategy(VERSION, self.data)

    def test_entries_come_from_the_latest_rebalance_top_n_and_are_eligible(self):
        entry = self.strategy.entry
        rebalance = strategy_lab.rebalance_days(self.data.panel.dates, "monthly")
        self.assertGreater(int(entry.sum().sum()), 10)
        self.assertFalse(entry["T05"].any())
        # Between rebalances the list is frozen: at most N names and the SAME names every day.
        period = rebalance.cumsum()
        for _, rows in entry.groupby(period.to_numpy()):
            listed = rows.any()
            self.assertLessEqual(int(listed.sum()), 3)
            self.assertTrue((rows.loc[:, listed].sum() > 0).all())
        # Each listed name passed the filter on its rebalance day.
        above = self.data.panel.close > factors.sma(self.data.panel.close, 200)
        on_rebalance = entry.loc[rebalance.to_numpy()]
        self.assertFalse((on_rebalance & ~above.loc[rebalance.to_numpy()]).any().any())

    def test_month_end_days_are_the_last_trading_day_of_each_month(self):
        dates = pd.bdate_range("2021-01-01", "2021-03-31")
        days = strategy_lab.rebalance_days(dates, "monthly")
        self.assertEqual(list(dates[days.to_numpy()]), [pd.Timestamp("2021-01-29"), pd.Timestamp("2021-02-26"),
                                                       pd.Timestamp("2021-03-31")])

    def test_an_unfinished_week_has_no_rebalance_day_yet(self):
        def days_until(last_day):
            dates = market_days("2026-12-14", last_day)
            flags = strategy_lab.rebalance_days(dates, "weekly")
            return [day.strftime("%m-%d") for day in dates[flags.to_numpy()]]

        self.assertEqual(days_until("2026-12-22"), ["12-18"])              # a Tuesday
        self.assertEqual(days_until("2026-12-23"), ["12-18"])
        self.assertEqual(days_until("2026-12-24"), ["12-18", "12-24"])     # Thursday, but Friday was Christmas

    def test_the_list_seen_on_each_day_is_the_one_the_later_replay_used(self):
        """What the daily job shows at the close of a day must be what the account is seen doing later."""
        version = replace(VERSION, rebalance="weekly")
        replay = strategy_lab.RankedStrategy(version, self.data)
        for day in self.data.panel.dates[-7:]:                             # covers every weekday
            seen = strategy_lab.RankedStrategy(version, FakeLabData(last_day=day))
            with self.subTest(day=day.date()):
                pd.testing.assert_series_equal(seen.on_list.loc[day], replay.on_list.loc[day])
                pd.testing.assert_series_equal(seen.exit.loc[day], replay.exit.loc[day])

    def test_engine_never_holds_more_than_max_positions_and_honours_exits(self):
        result = run_engine(self.data.stock_frames, self.strategy, self.strategy,
                            EngineConfig(starting_capital=32_000, max_positions=3, sizing_mode="equal_weight",
                                         fill_mode="next_open", stop_mode="widest", skip_unprotectable=True))
        self.assertGreater(len(result.trades), 5)
        calendar = result.equity.index
        open_count = pd.Series(0, index=calendar)
        for trade in result.trades:
            open_count[(calendar >= trade.entry_date) & (calendar < trade.exit_date)] += 1
        self.assertLessEqual(int(open_count.max()), 3)
        self.assertTrue(all(t.ticker != "T05" for t in result.trades))
        self.assertTrue({t.exit_reason for t in result.trades} <= {"signal", "stop", "final"})

    def test_composite_renormalizes_over_available_factors(self):
        composite = self.strategy.composite.dropna(how="all")
        values = composite.to_numpy()
        finite = values[np.isfinite(values)]
        self.assertTrue(((finite > 0) & (finite <= 1)).all())


if __name__ == "__main__":
    unittest.main()
