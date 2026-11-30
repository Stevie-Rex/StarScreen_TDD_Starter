# StarScreen Cinema: feature cards

Work through these in order with your partner (Activity 2).
Partner A writes the failing test and runs pytest to show red.
Partner B writes the smallest code that makes it green.
Then swap roles, and swap who shares their screen.

All prices are in pence (whole numbers). 500 means £5.00.

## Card 1: senior price
People aged 65 and over pay 600p.
Test the boundary: 64 pays 900p, 65 pays 600p.

## Card 2: invalid ages
`ticket_price` raises `ValueError` when the age is below 0, above 120,
or not a whole number (for example 30.5 or "ten").
Use `pytest.raises(ValueError)`. 0 and 120 are still valid.

## Card 3: basket total
`basket_total(ages)` takes a list of ages and returns the total in pence.
An empty list costs 0.
Example: [30, 8] costs 1400.

## Card 4: family discount
The basket gets 10% off when it has at least 2 adults (12 and over)
and at least 2 children (under 12).
Example: [40, 38, 9, 6] is 2800 before the discount and 2520 after.
Test a basket that is one child short: [40, 38, 9] gets no discount.

## Card 5: discount codes
`apply_code(total, code)` takes 20% off when the code is "STUDENT".
Any other code raises `ValueError`.
Example: apply_code(900, "STUDENT") returns 720.

## Card 6 (stretch): parametrize
Rewrite your boundary tests as one test using
`@pytest.mark.parametrize`, for example ages 11, 12, 64 and 65.
