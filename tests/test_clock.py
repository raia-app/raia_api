from datetime import date

from raia.clock import Clock, FixedClock, SystemClock


def test_fixed_clock_always_returns_the_given_date():
    clock = FixedClock(date(2026, 12, 10))

    assert clock.today() == date(2026, 12, 10)

def test_system_clock_returns_the_computer_date():
    clock = SystemClock()

    assert clock.today() == date.today()

def test_both_clocks_follow_the_clock_contract():
    assert isinstance(FixedClock(date(2026, 12, 10)), Clock)
    assert isinstance(SystemClock(), Clock)
