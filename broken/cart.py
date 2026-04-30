"""Tiny shopping-cart-ish helper with a classic Python footgun.

Bug: `items=[]` is evaluated once at function-definition time, so every
call that omits `items` shares the SAME list object. Adding to one cart
leaks into the next.
"""


def add_item(name, items=None):
    if items is None:
        items = []
    items.append(name)
    return items


def make_cart(name):
    """Build a fresh cart for `name` — or so the caller thinks."""
    return add_item(name)
