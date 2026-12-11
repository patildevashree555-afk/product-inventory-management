"""Pytest tests for the inventory management functions."""

import pytest

from inventory import apply_discount, calculate_total_price, check_stock


@pytest.mark.parametrize(
    ("price", "quantity", "expected"),
    [(10, 3, 30), (0, 5, 0), (12.50, 2, 25)],
)
def test_calculate_total_price_valid(price, quantity, expected):
    assert calculate_total_price(price, quantity) == expected


@pytest.mark.parametrize(
    ("price", "quantity", "error"),
    [
        (-1, 2, ValueError),
        (10, -1, ValueError),
        ("10", 2, TypeError),
        (10, 2.5, TypeError),
    ],
)
def test_calculate_total_price_invalid(price, quantity, error):
    with pytest.raises(error):
        calculate_total_price(price, quantity)


@pytest.mark.parametrize(
    ("total", "discount", "expected"),
    [(100, 10, 90), (100, 0, 100), (100, 100, 0), (99.99, 10, 89.99)],
)
def test_apply_discount_valid(total, discount, expected):
    assert apply_discount(total, discount) == expected


@pytest.mark.parametrize(
    ("total", "discount", "error"),
    [
        (-10, 10, ValueError),
        (100, -1, ValueError),
        (100, 101, ValueError),
        ("100", 10, TypeError),
    ],
)
def test_apply_discount_invalid(total, discount, error):
    with pytest.raises(error):
        apply_discount(total, discount)


@pytest.mark.parametrize(
    ("available", "requested", "expected"),
    [(10, 5, True), (5, 5, True), (3, 4, False), (0, 0, True)],
)
def test_check_stock(available, requested, expected):
    assert check_stock(available, requested) is expected


@pytest.mark.parametrize(
    ("available", "requested", "error"),
    [
        (-1, 2, ValueError),
        (5, -1, ValueError),
        (5.5, 2, TypeError),
        (5, "2", TypeError),
    ],
)
def test_check_stock_invalid(available, requested, error):
    with pytest.raises(error):
        check_stock(available, requested)
