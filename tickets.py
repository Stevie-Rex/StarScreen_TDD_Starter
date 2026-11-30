# StarScreen Cinema pricing rules.
# Build this file one test at a time. Write a failing test in
# test_tickets.py FIRST, then write the smallest code here to make it pass.


def ticket_price(age):
    if age < 12:
        return 500
    return 900