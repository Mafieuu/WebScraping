# Services: the logic. No route, no status code here: plain Python.
from app.utils.text import clean_name

PRICES = {"rice": 500, "oil": 1200, "sugar": 700}


def list_prices(max_price: int | None = None) -> dict:
    """Return all the prices, or only the products priced at max_price or less.

    max_price: an optional ceiling. None means "no filter".
    """
    if max_price is None:
        return PRICES
    return {name: p for name, p in PRICES.items() if p <= max_price}


def get_price(name: str) -> int | None:
    """Return the price of a product, or None if the product does not exist.

    The name is cleaned first, so " Rice " finds "rice".
    """
    return PRICES.get(clean_name(name))


def add_product(name: str, price: int) -> bool:
    """Add a new product. Return True if it was added, False if it already exists."""
    name = clean_name(name)
    if name in PRICES:
        return False
    PRICES[name] = price
    return True


def change_price(name: str, price: int) -> bool:
    """Change the price of an existing product. Return False if the product does not exist."""
    name = clean_name(name)
    if name not in PRICES:
        return False
    PRICES[name] = price
    return True


def delete_product(name: str) -> bool:
    """Delete a product. Return True if it existed, False otherwise."""
    return PRICES.pop(clean_name(name), None) is not None
