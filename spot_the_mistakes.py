# SPOT THE MISTAKES (Activity: anatomy of a test file)
# This file has FIVE mistakes. Find each one and post its line number in the
# Teams chat. Don't run it - read it.
# Clue 1: look at this file's NAME as well as its contents.


def check_adult_price():
    assert ticket_price(30) == 900


def test_child_price():
    price = ticket_price(11)


def test_everything():
    assert ticket_price(11) == 500
    assert ticket_price(30) == 900
    assert ticket_price(70) == 600
    assert basket_total([30, 8]) == 1400


def test_printed_price():
    # ticket_price was written to PRINT the price instead of RETURNING it
    assert ticket_price(30) == 900
