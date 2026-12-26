"""Module 2 — Data engine.

Downloads historical OHLCV data from yfinance at a chosen candle interval
(hourly / daily / weekly / monthly), validates it strictly, and caches it
locally so repeated backtests are fully offline / zero-cost.

Strict validation (fail fast, no silent repair):
- empty result            -> EmptyDataError
- missing OHLCV column     -> MissingColumnError
- NaN in OHLCV columns     -> DataIntegrityError  (we never call .fillna())

Interval note (Yahoo limitation): intraday data ('1h') is only available for
roughly the last 730 days. Requesting '1h' over an older range returns nothing,
which surfaces as EmptyDataError — use a recent date range for hourly candles.
"""

import os

import pandas as pd

from errors import EmptyDataError, MissingColumnError, DataIntegrityError, ConfigurationError

REQUIRED_COLUMNS = ["Open", "High", "Low", "Close", "Volume"]
CACHE_DIR = "data_cache"

# Candle intervals we expose, mapped to the yfinance interval code.
SUPPORTED_INTERVALS = ("1h", "1d", "1wk", "1mo")


def fetch_data(ticker, start_date, end_date, interval="1d", use_cache=True):
    """Return a validated OHLCV DataFrame indexed by timestamp.

    `interval` selects the candle size (see SUPPORTED_INTERVALS). On a cache hit
    the data is loaded from disk; otherwise it is downloaded and then cached.
    Validation runs for BOTH paths so a corrupt cache still surfaces. The ticker
    is normalized to Yahoo's form first (e.g. 'brk.b' -> 'BRK-B').
    """
    _validate_interval(interval)
    ticker = normalize_ticker(ticker)
    cache_path = _cache_path(ticker, start_date, end_date, interval)

    if use_cache and os.path.exists(cache_path):
        df = _load_from_cache(cache_path, ticker)
    else:
        df = _download_and_prepare(ticker, start_date, end_date, interval)
        if use_cache:
            _save_to_cache(df, cache_path)

    _validate_no_nan(df, ticker)
    return df


def normalize_ticker(symbol):
    """Upper-case, strip, and convert share-class dots to Yahoo's dash form (BRK.B -> BRK-B)."""
    return symbol.strip().upper().replace(".", "-")


def prefetch(tickers, start_date, end_date, interval="1d", chunk_size=100):
    """Bulk-download every ticker not yet cached, in chunks, and cache the valid ones.

    One multi-ticker request per chunk is far faster than one request per ticker.
    Only frames that pass the same validation as `fetch_data` are cached; a ticker
    that fails (no data, NaNs) is simply left uncached, so the caller's subsequent
    `fetch_data` re-requests it alone and raises the precise named error. Returns the
    list of tickers newly cached.

    In a multi-ticker response every symbol shares one calendar, so a stock has
    all-NaN rows on days it did not trade (before listing, halts). Those rows are
    bars that do not exist for that stock and are dropped — exactly what a
    single-ticker download returns — while partially-NaN rows still fail validation.
    """
    import yfinance as yf  # network dependency, only needed for downloads

    _validate_interval(interval)
    wanted = list(dict.fromkeys(normalize_ticker(t) for t in tickers))
    missing = [t for t in wanted if not os.path.exists(_cache_path(t, start_date, end_date, interval))]
    cached = []
    for first in range(0, len(missing), chunk_size):
        chunk = missing[first:first + chunk_size]
        raw = yf.download(chunk, start=start_date, end=end_date, interval=interval,
                          auto_adjust=True, progress=False, group_by="ticker", threads=True)
        if raw is None or raw.empty:
            continue
        present = set(raw.columns.get_level_values(0))
        for ticker in chunk:
            if ticker not in present:
                continue
            frame = clean_bulk_frame(raw[ticker], daily=interval == "1d")
            if frame is None:
                continue
            _save_to_cache(frame, _cache_path(ticker, start_date, end_date, interval))
            cached.append(ticker)
    return cached


def clean_bulk_frame(raw_one, daily=True, now=None, prices_only=False):
    """One ticker's slice of a bulk download -> validated OHLCV frame, or None if unusable.

    daily: the bars are daily candles, so a bar for a session that has not closed yet is dropped
    (see drop_unfinished_session). `now` is for tests (default: the current time).
    prices_only: the ticker is read for its prices only (a benchmark), so newest bars whose
    prices are complete but whose volume is still blank are kept (see zero_blank_trailing_volume)."""
    if any(column not in raw_one.columns for column in REQUIRED_COLUMNS):
        return None
    df = raw_one[REQUIRED_COLUMNS].copy()
    df.index = pd.to_datetime(df.index)
    df.index.name = "Date"
    absent = df[["Open", "High", "Low", "Close"]].isna().all(axis=1)
    df = df[~absent]
    if daily:
        df = drop_unfinished_session(df, now)      # first: today's partial bar must not hide a blank behind it
    if prices_only:
        df = zero_blank_trailing_volume(df)
    # Yahoo can publish the newest bar(s) with a field still blank (e.g. an ETF's volume shortly
    # after the close). Drop such incomplete TRAILING bars — they arrive complete on the next
    # refresh — instead of rejecting the whole history; a gap in the middle is still unusable.
    complete = df.notna().all(axis=1).to_numpy()
    if not complete.any():
        return None
    df = df.iloc[: len(complete) - int(complete[::-1].argmax())]
    if bool(df.isna().any().any()):
        return None
    return df


def zero_blank_trailing_volume(df):
    """Set Volume to 0 on the newest bars whose four prices are present but whose volume is blank.

    Yahoo can publish an ETF's newest daily volume late, and the incomplete-trailing-bar trim would
    then keep the benchmark one day behind the stocks. A benchmark is read for its prices only (SPY
    is never a buy candidate), so its volume is not needed. Only the trailing run of such bars is
    touched: a blank volume in the middle of the history still rejects it. It does not help on nights
    when Yahoo has no prices at all for the ETFs' newest day (2026-12-22); paper_trading.py then
    leaves that day for the next run."""
    priced = df[["Open", "High", "Low", "Close"]].notna().all(axis=1).to_numpy()
    blank_volume = df["Volume"].isna().to_numpy()
    first = len(df)
    while first > 0 and priced[first - 1] and blank_volume[first - 1]:
        first -= 1
    if first == len(df):
        return df
    df = df.copy()
    df.iloc[first:, df.columns.get_loc("Volume")] = 0.0
    return df


MARKET_TZ = "America/New_York"
SESSION_SETTLED = pd.Timedelta(hours=16, minutes=30)   # 4 pm close + time for the final prints


def last_settled_day(now=None):
    """The newest calendar day whose US session is over: today from 16:30 New York time, else yesterday.

    Not checked for weekends or holidays. `now` is for tests (default: the current time)."""
    local = pd.Timestamp.now(tz=MARKET_TZ) if now is None else pd.Timestamp(now).tz_convert(MARKET_TZ)
    today = local.normalize()
    settled = today if local - today >= SESSION_SETTLED else today - pd.Timedelta(days=1)
    return settled.tz_localize(None)


def drop_unfinished_session(df, now=None):
    """Drop the last daily bar when it is TODAY's session and the US market has not closed yet.

    Downloaded while the market is open (or pre-market), Yahoo's newest daily bar is a partial,
    still-changing session. Treated as a close it would put intraday prices into the signals,
    the paper accounts and the app; the complete bar arrives on the next refresh after the close."""
    if df.empty or df.index[-1].normalize() <= last_settled_day(now):
        return df
    return df.iloc[:-1]


def _validate_interval(interval):
    """Fail fast on an unsupported candle interval."""
    if interval not in SUPPORTED_INTERVALS:
        raise ConfigurationError(
            f"interval must be one of {SUPPORTED_INTERVALS}, got {interval!r}"
        )


def _download_and_prepare(ticker, start_date, end_date, interval):
    """Download from yfinance, flatten columns, validate presence, slice to OHLCV."""
    import yfinance as yf  # network dependency, only needed on a cache miss

    raw = yf.download(
        ticker,
        start=start_date,
        end=end_date,
        interval=interval,
        auto_adjust=True,   # split/dividend-adjusted OHLC — correct for backtests
        progress=False,
    )

    if raw is None or raw.empty:
        intraday_hint = (
            " For '1h' candles Yahoo only serves ~730 days of history, so an older "
            "date range returns nothing — try a more recent range."
            if interval == "1h"
            else ""
        )
        raise EmptyDataError(
            f"yfinance returned no data for {ticker!r} between {start_date} and {end_date} "
            f"at interval {interval!r}. Check the ticker symbol and date range.{intraday_hint}"
        )

    df = _flatten_columns(raw, ticker)
    _validate_columns(df, ticker)
    df = df[REQUIRED_COLUMNS].copy()
    df.index = pd.to_datetime(df.index)
    df.index.name = "Date"
    df = _drop_forming_bar(df)
    return drop_unfinished_session(df) if interval == "1d" else df


def _flatten_columns(df, ticker):
    """Recent yfinance returns MultiIndex columns even for a single ticker.

    Collapse to the level that holds the OHLCV field names (the level containing
    'Close'). With a single ticker the other level is constant, so each field
    appears exactly once.
    """
    if not isinstance(df.columns, pd.MultiIndex):
        return df

    for level in range(df.columns.nlevels):
        level_values = set(df.columns.get_level_values(level))
        if "Close" in level_values:
            flattened = df.copy()
            flattened.columns = df.columns.get_level_values(level)
            return flattened

    raise MissingColumnError(
        f"{ticker}: could not locate OHLCV fields in MultiIndex columns {list(df.columns)}"
    )


def _validate_columns(df, ticker):
    """Raise if any required OHLCV column is missing."""
    missing = [column for column in REQUIRED_COLUMNS if column not in df.columns]
    if missing:
        raise MissingColumnError(
            f"{ticker}: missing required columns {missing}; got {list(df.columns)}"
        )


def _drop_forming_bar(df):
    """Drop trailing still-forming session bars (OHLC all NaN).

    yfinance serves a row for the current, not-yet-finalized session with NaN OHLC
    (often with a partial Volume) until the day's data settles. That is an
    incomplete observation, not corrupt history, so we remove only such TRAILING
    rows — never fill them, and never touch interior NaNs (which remain a hard
    DataIntegrityError via `_validate_no_nan`). Decisions then run on the latest
    COMPLETE bar.
    """
    ohlc = ["Open", "High", "Low", "Close"]
    while len(df) and bool(df[ohlc].iloc[-1].isna().all()):
        df = df.iloc[:-1]
    return df


def _validate_no_nan(df, ticker):
    """Raise if any OHLCV value is NaN. We never silently fill missing data."""
    nan_counts = df[REQUIRED_COLUMNS].isna().sum()
    offending = nan_counts[nan_counts > 0]
    if not offending.empty:
        raise DataIntegrityError(
            f"{ticker}: NaN values found in OHLCV data -> {offending.to_dict()}. "
            f"Refusing to fill; fix the source data or date range."
        )


def _cache_path(ticker, start_date, end_date, interval):
    """Build a filesystem-safe cache path keyed by ticker + date range + interval."""
    safe_ticker = ticker.replace("/", "_").replace("\\", "_")
    return os.path.join(CACHE_DIR, f"{safe_ticker}_{start_date}_{end_date}_{interval}.csv")


def _load_from_cache(cache_path, ticker):
    """Load a previously cached frame and re-establish OHLCV columns."""
    df = pd.read_csv(cache_path, index_col=0, parse_dates=True)
    df.index.name = "Date"
    _validate_columns(df, ticker)
    # Clean any forming bar a previous (mid-session) run may have cached.
    return _drop_forming_bar(df[REQUIRED_COLUMNS].copy())


def _save_to_cache(df, cache_path):
    """Persist a validated frame to the cache directory."""
    os.makedirs(CACHE_DIR, exist_ok=True)
    df.to_csv(cache_path)
