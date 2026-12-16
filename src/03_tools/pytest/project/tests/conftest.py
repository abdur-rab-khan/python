import pytest

from ..src.cart import ShoppingCart


@pytest.fixture
def empty_cart():
    """Fixture that returns an empty shopping cart."""
    return ShoppingCart()


@pytest.fixture
def filled_cart():
    """Fixture that returns a shopping cart with some items."""
    cart = ShoppingCart()
    cart.add_item("coffee", 150, 2)
    cart.add_item("sandwitch", 100, 1)
    return cart
