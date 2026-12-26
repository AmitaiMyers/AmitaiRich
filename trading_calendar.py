"""The US stock market's trading days (NYSE rules), independent of any downloaded data.

Used to tell a day that is missing from the data from a day on which the market was closed, and
to ignore bars that Yahoo sometimes returns for a closed day (it did for Thanksgiving 2026).
"""

import pandas as pd
from pandas.tseries.holiday import (AbstractHolidayCalendar, GoodFriday, Holiday, USLaborDay, USMartinLutherKingJr,
                                    USMemorialDay, USPresidentsDay, USThanksgivingDay, nearest_workday,
                                    sunday_to_monday)

# Whole-day closures that follow no yearly rule. Add a new one here when the exchange announces it.
SPECIAL_CLOSURES = pd.DatetimeIndex([
    "2001-09-11", "2001-09-12", "2001-09-13", "2001-09-14",   # September 11 attacks
    "2004-06-11", "2007-01-02", "2018-12-05", "2025-01-09",   # days of mourning for presidents
    "2012-10-29", "2012-10-30",                               # Hurricane Sandy
])


class NyseHolidays(AbstractHolidayCalendar):
    rules = [
        Holiday("New Year's Day", month=1, day=1, observance=sunday_to_monday),   # a Saturday one is not moved
        USMartinLutherKingJr,
        USPresidentsDay,
        GoodFriday,
        USMemorialDay,
        Holiday("Juneteenth", month=6, day=19, start_date="2022-01-01", observance=nearest_workday),
        Holiday("Independence Day", month=7, day=4, observance=nearest_workday),
        USLaborDay,
        USThanksgivingDay,
        Holiday("Christmas Day", month=12, day=25, observance=nearest_workday),
    ]


def market_days(start, end):
    """DatetimeIndex of every day the US stock market was open from `start` to `end` (both included)."""
    weekdays = pd.bdate_range(start, end)
    return weekdays.difference(NyseHolidays().holidays(start, end)).difference(SPECIAL_CLOSURES)
