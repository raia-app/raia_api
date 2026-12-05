from datetime import date

from raia.clock import FixedClock


def test_fixed_clock_always_returns_the_given_date():
    clock = FixedClock(date(2026, 12, 10))

    assert clock.today() == date(2026, 12, 10)
