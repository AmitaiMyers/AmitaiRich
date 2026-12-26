"""Is any trading day missing? Compares the saved data with the real US market days.

    python history_check.py      # last step of the Paper trading job; fails if a daily list is missing

Checks, from the first logged day to the newest one:
  * signal_log/ has a record of every market day (missing one -> error);
  * the newest record is at most one market day behind the last closed session (older -> error);
  * no logged list is empty (reported: such a record was made from bad data);
  * no stock's price history skips a market day (reported: Yahoo has no bar, usually a trading halt).
"""

import market_data
import signal_log
import trading_calendar
import universe_history
from data_engine import last_settled_day
from errors import DataIntegrityError

MAX_DAYS_BEHIND = 1   # Yahoo can publish SPY's newest price a day late (see paper_trading.check_benchmarks)


def missing_records(recorded):
    """Market days between the first and the newest record that have none."""
    return [day for day in _iso(trading_calendar.market_days(recorded[0], recorded[-1])) if day not in recorded]


def days_behind(recorded, now=None):
    """Market days that closed after the newest record."""
    days = _iso(trading_calendar.market_days(recorded[-1], last_settled_day(now)))
    return [day for day in days if day > recorded[-1]]


def empty_lists(recorded):
    """[(date, strategy)] for every logged list without a single name."""
    return [(day, strategy) for day in recorded for strategy in ("v0", "v7")
            if not signal_log.load_record(day)[strategy]["list"]]


def price_gaps(frames, start, end):
    """{ticker: [missing days]} for every history that skips market days it should have, `start` to `end`.

    Days before a stock's first bar and after its last one are not gaps (listed later, delisted)."""
    days = trading_calendar.market_days(start, end)
    gaps = {}
    for ticker, frame in frames.items():
        traded = days[(days >= frame.index[0]) & (days <= frame.index[-1])]
        missing = traded.difference(frame.index)
        if len(missing):
            gaps[ticker] = _iso(missing)
    return gaps


def _iso(days):
    return list(days.strftime("%Y-%m-%d"))


def run():
    recorded = signal_log.recorded_days()
    missing, behind = missing_records(recorded), days_behind(recorded)
    print(f"daily lists: {len(recorded)} days from {recorded[0]} to {recorded[-1]}, missing: {missing or 'none'}, "
          f"not written yet: {behind or 'none'}")
    print(f"empty lists: {empty_lists(recorded) or 'none'}")
    tickers = universe_history.research_universe() + list(market_data.BENCHMARKS)
    gaps = price_gaps(market_data.load_prices(tickers), recorded[0], recorded[-1])
    print(f"prices: {len(gaps)} histories skip a market day: {gaps or 'none'}")
    if missing:
        raise DataIntegrityError(f"No daily list for {missing}: SPY or RSP has no price for these market days. "
                                 f"If the exchange was closed, add them to trading_calendar.SPECIAL_CLOSURES.")
    if len(behind) > MAX_DAYS_BEHIND:
        raise DataIntegrityError(f"The newest daily list is {recorded[-1]}; {behind} have closed since.")


if __name__ == "__main__":
    run()
