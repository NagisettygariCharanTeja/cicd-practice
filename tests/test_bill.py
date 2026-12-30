import pytest

from bill import split_bill


def test_splits_evenly_with_tip():
    assert split_bill(100, 4, tip_percent=20) == 30


def test_no_tip():
    assert split_bill(90, 3, tip_percent=0) == 30


def test_rejects_zero_people():
    with pytest.raises(ValueError):
        split_bill(100, 0)
