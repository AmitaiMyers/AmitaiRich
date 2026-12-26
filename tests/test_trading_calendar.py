"""trading_calendar: the rule-based calendar agrees with the real number of NYSE sessions each year."""

import unittest

import pandas as pd

from trading_calendar import market_days

SESSIONS_PER_YEAR = {2000: 252, 2001: 248, 2002: 252, 2003: 252, 2004: 252, 2005: 252, 2006: 251, 2007: 251,
                     2008: 253, 2009: 252, 2010: 252, 2011: 252, 2012: 250, 2013: 252, 2014: 252, 2015: 252,
                     2016: 252, 2017: 251, 2018: 251, 2019: 252, 2020: 253, 2021: 252, 2022: 251, 2023: 250,
                     2024: 252, 2025: 250}


class MarketDaysTest(unittest.TestCase):
    def test_sessions_per_year(self):
        for year, sessions in SESSIONS_PER_YEAR.items():
            with self.subTest(year=year):
                self.assertEqual(len(market_days(f"{year}-01-01", f"{year}-12-31")), sessions)

    def test_holidays_are_closed_and_early_closes_are_open(self):
        days = market_days("2026-11-20", "2026-12-31")
        for closed in ("2026-11-26", "2026-12-25"):
            self.assertNotIn(pd.Timestamp(closed), days)
        for half_day in ("2026-11-27", "2026-12-24"):
            self.assertIn(pd.Timestamp(half_day), days)

    def test_no_days_when_the_end_is_before_the_start(self):
        self.assertEqual(len(market_days("2026-12-25", "2026-12-24")), 0)


if __name__ == "__main__":
    unittest.main()
