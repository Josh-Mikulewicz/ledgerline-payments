import pytest

from ledgerline.fees import calculate_fee, split_charge


def test_growth_fee_on_ten_dollars():
    assert calculate_fee(1000, "growth") == 29


def test_starter_fee_rounds_half_up():
    # 1,500 x 3.5% = 52.5 -> 53
    assert calculate_fee(1500, "starter") == 53


@pytest.mark.parametrize("gross", [1000, 1999, 4999, 12000])
def test_split_adds_up(gross):
    split = split_charge(gross, "growth")
    assert split.fee + split.net == gross


def test_rejects_non_positive_amounts():
    with pytest.raises(ValueError):
        split_charge(0, "growth")


def test_rejects_unknown_tier():
    with pytest.raises(ValueError):
        split_charge(1000, "platinum")
