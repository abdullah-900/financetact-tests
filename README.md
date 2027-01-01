# FinanceTact calculator tests

A pytest suite that drives the calculators on [financetact.com](https://financetact.com)
in a real browser and checks the figures they return. It runs against the
public pages, so it tests the site as a visitor gets it.

## Run it

```bash
pip install -r requirements.txt
pytest
```

The suite uses the Chrome already installed on the machine. If yours is
somewhere else, set `CHROME_PATH`. To point the tests at a local build instead
of the live site, set `BASE_URL`:

```bash
BASE_URL=http://localhost:8080 pytest
```

Sixteen tests, about forty seconds.

## What it covers

| File | Covers |
|---|---|
| `test_invoice.py` | Subtotal, tax and total on the invoice generator, across tax rates including 0% and 8% |
| `test_debt_payoff.py` | Payoff schedules at 0% interest, with a second balance, and with an extra monthly payment |
| `test_mortgage.py` | How the monthly payment responds to the interest rate, including negative and decimal rates |
| `test_break_even.py` | Break-even units and contribution margin, target-profit rounding, and a price below variable cost |

## How it is put together

`tests/conftest.py` holds the browser fixture and three helpers: `open_page`
loads a page and waits for its scripts, `fill` types into a field and fires the
events the page listens for, and `money` turns "$1,020.00" into `1020.0` so
tests compare numbers rather than strings.

## Adding a test

Copy the test closest to what you want to check, change the inputs, and assert
on what the page prints. Tests that need a second item row or a second debt
click the page's own "add" button first, as `test_cleared_debt_payment_rolls_into_the_next_balance`
does.
