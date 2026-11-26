import pytest
from src.discounts import calculate_discount, apply_bulk_discount

@pytest.mark.parametrize(("price", "percentage", "expected"), [
    (100, 10, 90.0),
    (49.99, 20, 39.99),
    (100, 0, 100.0),
    (100, 100, 0.0),
])
def test_calculate_discount(price, percentage, expected):
    assert calculate_discount(price, percentage) == expected

@pytest.mark.parametrize(("price", "percentage"), [
    (-1, 10),
    (100, -1),
    (100, 101),
])
def test_invalid_values_are_rejected(price, percentage):
    with pytest.raises(ValueError):
        calculate_discount(price, percentage)

def test_bulk_discount():
    assert apply_bulk_discount([100, 200], 10) == [90.0, 180.0]
    
    
def test_rejects_string_price():
    with pytest.raises(TypeError):
        calculate_discount("5000", 10)


def test_rejects_nan_price():
    with pytest.raises(ValueError):
        calculate_discount(float("nan"), 10)


def test_rejects_infinite_price():
    with pytest.raises(ValueError):
        calculate_discount(float("inf"), 10)


def test_rejects_boolean_price():
    with pytest.raises(TypeError):
        calculate_discount(True, 10)
