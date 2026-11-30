# Tests for tickets.py.
# Every test function name starts with test_ so pytest can find it.
# Write ONE test, run pytest, see it fail (red), then write the code.

# from tickets import ticket_price

import pytest
from tickets import ticket_price

def test_adults_pay_900p():
    assert ticket_price(30) == 900

def test_child_pay_500():
    assert ticket_price(11) == 500

def test_12_year_old_pays_900():
    assert ticket_price(12) == 900