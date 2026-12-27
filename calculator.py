"""Calculator helpers for the interactive rebase demo."""

from __future__ import division


def add(a, b):
    """Return the sum of a and b."""
    return a + b


def subtract(a, b):
    """Return the difference between a and b."""
    return a - b


def multiply(a, b):
    """Return the product of a and b."""
    return a * b


def divide(a, b):
    """Return a divided by b, rejecting division by zero."""
    if b == 0:
        raise ValueError("cannot divide by zero")
    return a / b
