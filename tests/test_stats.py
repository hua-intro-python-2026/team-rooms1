from app.records import SAMPLE
from app.stats import is_free


def test_overlap():
    assert is_free(SAMPLE, "A12", "Monday", 11, 13) is False


def test_consecutive():
    assert is_free(SAMPLE, "A12", "Monday", 12, 14) is True


def test_empty_bookings():
    assert is_free([], "A12", "Monday", 10, 12) is True


def test_different_day():
    assert is_free(SAMPLE, "A12", "Saturday", 10, 12) is True
