"""Regression test for the shared-mutable-default-arg bug.

Two independent calls to make_cart() must NOT share state.
Fails on the broken version, passes after the fix.
"""

from broken.cart import make_cart, add_item


def test_independent_carts():
    cart_a = make_cart("apple")
    cart_b = make_cart("banana")
    assert cart_a == ["apple"], f"cart_a leaked: {cart_a}"
    assert cart_b == ["banana"], f"cart_b leaked: {cart_b}"
    assert cart_a is not cart_b, "carts share the same list object"


def test_explicit_items_still_works():
    existing = ["x"]
    out = add_item("y", existing)
    assert out == ["x", "y"]
    assert out is existing
