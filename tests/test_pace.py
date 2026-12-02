import pytest

from raia.pace import Pace


def test_28_minutes_for_1500_meters_is_1_52_per_100_meters():
    pace = Pace.from_swim(duration_in_seconds=28 * 60, distance_in_meters=1500)
    assert pace.minutes_and_seconds == (1, 52)


def test_pace_with_zero_distance_is_rejected():
    with pytest.raises(ValueError):
        Pace.from_swim(duration_in_seconds=600, distance_in_meters=0)
