"""Product inventory calculations and stock checks."""

import logging
from pathlib import Path

LOG_FILE = Path(__file__).with_name("application.log")

logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    encoding="utf-8",
)
logger = logging.getLogger(__name__)


def _validate_number(value: float, name: str) -> None:
    """Validate that a value is a real number and not a boolean."""
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(f"{name} must be a number.")
    if value < 0:
        raise ValueError(f"{name} cannot be negative.")


def calculate_total_price(price: float, quantity: int) -> float:
    """Return price multiplied by quantity."""
    _validate_number(price, "Price")
    if isinstance(quantity, bool) or not isinstance(quantity, int):
        raise TypeError("Quantity must be an integer.")
    if quantity < 0:
        raise ValueError("Quantity cannot be negative.")

    total = round(price * quantity, 2)
    logger.info(
        "Total price calculated: price=%s quantity=%s total=%s", price, quantity, total
    )
    return total


def apply_discount(total: float, discount_percent: float) -> float:
    """Return the total after applying a percentage discount."""
    _validate_number(total, "Total")
    _validate_number(discount_percent, "Discount percentage")
    if discount_percent > 100:
        raise ValueError("Discount percentage must be between 0 and 100.")

    discounted_total = round(total * (1 - discount_percent / 100), 2)
    logger.info(
        "Discount applied: total=%s discount=%s result=%s",
        total,
        discount_percent,
        discounted_total,
    )
    return discounted_total


def check_stock(available_stock: int, requested_quantity: int) -> bool:
    """Return True when enough stock is available; otherwise return False."""
    for value, name in (
        (available_stock, "Available stock"),
        (requested_quantity, "Requested quantity"),
    ):
        if isinstance(value, bool) or not isinstance(value, int):
            raise TypeError(f"{name} must be an integer.")
        if value < 0:
            raise ValueError(f"{name} cannot be negative.")

    is_available = requested_quantity <= available_stock
    if is_available:
        logger.info(
            "Stock available: available=%s requested=%s",
            available_stock,
            requested_quantity,
        )
    else:
        logger.warning(
            "Insufficient stock: available=%s requested=%s",
            available_stock,
            requested_quantity,
        )
    return is_available


def main() -> None:
    """Run a small interactive inventory demonstration."""
    print("=== Product Inventory Management System ===")
    try:
        price = float(input("Enter product price: "))
        quantity = int(input("Enter quantity: "))
        discount = float(input("Enter discount percentage (0-100): "))
        available_stock = int(input("Enter available stock: "))

        total = calculate_total_price(price, quantity)
        final_total = apply_discount(total, discount)
        stock_available = check_stock(available_stock, quantity)

        print(f"Total price: ₹{total:.2f}")
        print(f"Price after discount: ₹{final_total:.2f}")
        print("Stock status:", "Available" if stock_available else "Insufficient stock")
    except (TypeError, ValueError) as error:
        logger.error("Invalid input: %s", error)
        print(f"Error: {error}")
    except (EOFError, KeyboardInterrupt):
        logger.warning("Application input cancelled by user.")
        print("\nApplication cancelled.")


if __name__ == "__main__":
    main()
