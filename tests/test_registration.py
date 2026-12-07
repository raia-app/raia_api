from datetime import date

import pytest

from raia.clock import FixedClock
from raia.registration import check_not_in_future

CLOCK = FixedClock(date(2026, 12, 6))


def test_workout_in_the_future_is_rejected():
    with pytest.raises(ValueError):
        check_not_in_future(date(2026, 12, 7), CLOCK)


def test_workout_today_is_accepted():
    check_not_in_future(date(2026, 12, 6), CLOCK)


def test_workout_in_the_past_is_accepted():
    check_not_in_future(date(2026, 12, 5), CLOCK)
