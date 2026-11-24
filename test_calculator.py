"""Automated tests for calculator.py."""

from decimal import Decimal

from calculator import build_schedule, calculate_interest, round_money

import pytest

def test_round_money_rounds_half_up():
    assert round_money(Decimal("55.125")) == Decimal("55.13")


def test_calculate_interest_one_year():
    assert calculate_interest(Decimal("1000"), Decimal("5")) == Decimal("50.00")


def test_build_schedule_has_one_row_per_year():
    rows = build_schedule(Decimal("1000"), Decimal("5"), 3)
    assert len(rows) == 3


def test_build_schedule_third_year():
    rows = build_schedule(Decimal("1000"), Decimal("5"), 3)
    assert rows[2]["interest"] == Decimal("55.13")
    assert rows[2]["end_balance"] == Decimal("1157.63")

def test_rejects_zero_initial_amount ():
    with pytest.raises(ValueError):
        build_schedule(Decimal("0"), Decimal("5"), 3)

def test_rejects_zero_rate():
    with pytest.raises(ValueError):
        build_schedule(Decimal("1000"), Decimal("0"), 3)

def test_rejects_fractional_years():
    with pytest.raises(ValueError):
        build_schedule(Decimal("1000"), Decimal("5"), 2.5)

def test_rejects_more_than_max_years():
    with pytest.raises(ValueError):
        build_schedule(Decimal("1000"), Decimal("5"), 101)

def test_handles_extreme_values():
    rows = build_schedule(Decimal("1000000000"), Decimal("100"), 100)
    assert len(rows) == 100