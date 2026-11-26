"""Small, non-sensitive practice module used for a supervised AI-assistance exercise."""
import math
from collections.abc import Iterable
def calculate_discount(price: float, percentage: float) -> float:
    """Return the discounted price, rounded to 2 decimal places."""
    if not isinstance(price, (int, float)) or isinstance(price, bool):
        raise TypeError("price must be a number")
    if not math.isfinite(price):
        raise ValueError("price must be a finite number")
    if price < 0:
        raise ValueError("price cannot be negative")
    if not isinstance(percentage, (int, float)) or isinstance(percentage, bool):
        raise TypeError("percentage must be a number")
    if not math.isfinite(percentage):
        raise ValueError("percentage must be a finite number")
    if not 0 <= percentage <= 100:
        raise ValueError("percentage must be between 0 and 100")
    return round(price * (1 - percentage / 100), 2)
def apply_bulk_discount(
    prices: Iterable[float],
    percentage: float
) -> list[float]:
    """Apply the same validated discount to a collection of prices."""
    return [calculate_discount(price, percentage) for price in prices]