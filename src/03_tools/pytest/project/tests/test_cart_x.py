import pytest

from .conftest import empty_cart, filled_cart


def test_subtotal(filled_cart):
    assert filled_cart.subtotal() == 400


def test_subtotal_empty_cart(empty_cart):
    assert empty_cart.subtotal() == 0


def test_add_item_with_negative_price(empty_cart):
    with pytest.raises(ValueError, match="Price must be positive"):
        empty_cart.add_item("item", -10, 1)


def test_add_item_with_zero_quantity(empty_cart):
    with pytest.raises(ValueError, match="Quantity must be at least 1"):
        empty_cart.add_item("item", 10, 0)


def test_fake_coupon_code(filled_cart):
    with pytest.raises(ValueError, match="Invalid coupon code"):
        filled_cart.apply_coupon("FAKECODE")


@pytest.mark.parametrize(
    "coupon_code, expected_total",
    [
        ("SAVE10", 360.0),
        ("FLAT50", 350.0),
        ("FREE", 0.0),
    ],
    ids=["10% off", "Flat 50 off", "Free order"],
)
def test_apply_coupon(filled_cart, coupon_code, expected_total):
    assert filled_cart.apply_coupon(coupon_code) == expected_total


@pytest.mark.skip(
    reason="Payment gateway is not implemented yet, skipping this test for demonstration purposes"
)
def test_refund_to_upi(filled_cart):
    with pytest.raises(NotImplementedError, match="UPI refund not built yet"):
        filled_cart.refund_to_upi("user@upi")


@pytest.mark.xfail(reason="Split bill feature is not implemented yet, expected to fail")
def test_spilt_bill(filled_cart):
    with pytest.raises(NotImplementedError, match="Split bill not built yet"):
        filled_cart.split_bill(0)
