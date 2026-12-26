"""Point-in-time universe: historical S&P 500 membership + the extended (current) lists.

Two tiers (see GOAL_SPEC.md):
  * CORE — historical S&P 500 members on each date (universe_cache/sp500_history.csv). A stock is
    eligible only while it was actually in the index, which removes most survivorship bias.
    The rows up to 2026-08-18 are the 2026-09-07 version of github.com/fja05680/sp500 (MIT licence),
    the one all research and paper trading used; later rows are added by the daily job
    (`python universe_history.py update`) when Wikipedia's current list changes.
  * EXTENDED — today's S&P 400 (mid caps), S&P 600 (small caps), Nasdaq-100, watchlist and
    Magic Formula lists. These are CURRENT lists, so they are survivor-biased; they are used
    for the live scan and as a clearly-labelled secondary research universe.

Residual bias: Yahoo has no prices for most delisted companies, and some old tickers were
later reused by different companies. `member_matrix` therefore only marks a historical member
as eligible on dates where its Yahoo history actually exists (a reused ticker's history starts
long after the old membership, so the old membership simply never becomes eligible).
"""

import io
import os
import sys

import pandas as pd
import requests

import universe
from data_engine import last_settled_day, normalize_ticker
from errors import DataIntegrityError, EmptyDataError

DATA_DIR = os.environ.get("MARKET_DATA_DIR", "market_data")
HISTORY_PATH = os.path.join("universe_cache", "sp500_history.csv")
MIN_MEMBERS, MAX_MEMBERS = 495, 510   # the index has 500 companies, a few with two share classes
WIKI_LISTS = {
    "sp400": "https://en.wikipedia.org/wiki/List_of_S%26P_400_companies",
    "sp600": "https://en.wikipedia.org/wiki/List_of_S%26P_600_companies",
}
HEADERS = {"User-Agent": "Mozilla/5.0 (AmitaiRich research)"}
RESEARCH_START = "2004-01-01"


def sp500_snapshots():
    """DataFrame indexed by date with a `tickers` column (frozenset, Yahoo-normalized).

    Read from the repository (HISTORY_PATH), so no other site has to be up for the daily job. Each
    row is the full index from its date on; the last row is today's index (see record_current_sp500)."""
    raw = pd.read_csv(HISTORY_PATH, parse_dates=["date"]).sort_values("date")
    if raw.empty:
        raise EmptyDataError(f"{HISTORY_PATH} has no membership rows")
    tickers = raw["tickers"].map(lambda s: frozenset(normalize_ticker(t) for t in s.split(",")))
    return pd.DataFrame({"tickers": tickers.to_numpy()}, index=pd.DatetimeIndex(raw["date"], name="date"))


def record_current_sp500(now=None):
    """Append today's S&P 500 (Wikipedia) to the history when it differs from the last row.

    The row is dated by the last closed session, i.e. the day whose lists it is first used for.
    Earlier days' rows are never changed: they are what the daily runs knew on those days.
    `now` is for tests (default: the current time)."""
    members = frozenset(_wiki_symbols(universe.SP500_URL))
    if not MIN_MEMBERS <= len(members) <= MAX_MEMBERS:
        raise DataIntegrityError(f"Wikipedia lists {len(members)} S&P 500 members, expected "
                                 f"{MIN_MEMBERS}-{MAX_MEMBERS}; the membership history was not changed.")
    snapshots = sp500_snapshots()
    known = snapshots["tickers"].iloc[-1]
    if members == known:
        print(f"S&P 500: no change since {snapshots.index[-1].date()}")
        return
    day = last_settled_day(now).strftime("%Y-%m-%d")
    history = pd.read_csv(HISTORY_PATH)
    today_row = pd.DataFrame({"date": [day], "tickers": [",".join(sorted(members))]})
    pd.concat([history[history["date"] < day], today_row]).to_csv(HISTORY_PATH, index=False)
    print(f"S&P 500 from {day}: added {sorted(members - known)}, removed {sorted(known - members)}")


def sp500_members_since(start=RESEARCH_START):
    """Every symbol that was an S&P 500 member at any time since `start` (sorted)."""
    snapshots = sp500_snapshots()
    before = snapshots[snapshots.index <= pd.Timestamp(start)]
    from_row = before.index[-1] if len(before) else snapshots.index[0]
    union = set()
    for members in snapshots.loc[from_row:, "tickers"]:
        union |= members
    return sorted(union)


def member_matrix(calendar, tickers):
    """Boolean dates x tickers: was each ticker an S&P 500 member on each calendar date?"""
    snapshots = sp500_snapshots()
    rows = snapshots["tickers"].reindex(calendar, method="ffill")
    known = rows.notna().to_numpy()
    data = {t: [bool(k) and t in members for k, members in zip(known, rows.to_numpy())] for t in tickers}
    return pd.DataFrame(data, index=calendar)


def _wiki_symbols(url):
    html = requests.get(url, headers=HEADERS, timeout=30).text
    for table in pd.read_html(io.StringIO(html)):
        for column in table.columns:
            if str(column).strip().lower() in ("symbol", "ticker", "ticker symbol"):
                symbols = [normalize_ticker(s) for s in table[column].astype(str)]
                return [s for s in symbols if s and s != "NAN"]
    raise EmptyDataError(f"no symbol column found at {url}")


def extended_lists(refresh=False):
    """{list name: [tickers]} for the current (survivor-biased) extended universe."""
    lists = {}
    for name, url in WIKI_LISTS.items():
        path = os.path.join(DATA_DIR, f"{name}.csv")
        if refresh or not os.path.exists(path):
            os.makedirs(DATA_DIR, exist_ok=True)
            pd.DataFrame({"symbol": _wiki_symbols(url)}).to_csv(path, index=False)
        lists[name] = pd.read_csv(path)["symbol"].astype(str).tolist()
    for scope in ("nasdaq100", "watchlist", "magic_formula"):
        lists[scope] = universe.get_universe(scope)
    return lists


def research_universe():
    """Core (historical S&P 500 since 2004) + extended lists, de-duplicated."""
    tickers = sp500_members_since()
    for names in extended_lists().values():
        tickers += names
    return list(dict.fromkeys(tickers))


def _cli(argv):
    if argv != ["update"]:
        print("usage: python universe_history.py update")
        sys.exit(1)
    record_current_sp500()


if __name__ == "__main__":
    _cli(sys.argv[1:])
