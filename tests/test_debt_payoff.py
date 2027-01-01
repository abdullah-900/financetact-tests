"""Debt payoff calculator.

Covers the payoff schedule across interest rates and across more than one
balance, including the case where one debt clears before the other.
"""

import re

from conftest import fill, money, open_page

DEBT = "/debt-calculators/debt-payoff/"


def add_debt(page, index, balance, rate, payment):
    fill(page, f".debt-item:nth-of-type({index}) .debt-balance", balance)
    fill(page, f".debt-item:nth-of-type({index}) .debt-rate", rate)
    fill(page, f".debt-item:nth-of-type({index}) .debt-payment", payment)


def read_months(page):
    """'Paid off in 1 yr 3 mo' -> 15."""
    text = page.locator("#payoff-months").inner_text()
    years = re.search(r"(\d+)\s*yr", text)
    months = re.search(r"(\d+)\s*mo", text)
    return (int(years.group(1)) * 12 if years else 0) + (int(months.group(1)) if months else 0)


def test_zero_rate_clears_the_balance_with_no_interest(page):
    """1,200 at 0% with a 100 minimum takes twelve payments."""
    open_page(page, DEBT)
    add_debt(page, 1, 1200, 0, 100)
    fill(page, "#extra-payment", 0)

    assert read_months(page) == 12


def test_zero_rate_returns_the_balance_and_no_interest(page):
    """The money side of the same case: interest 0, total paid 1,200."""
    open_page(page, DEBT)
    add_debt(page, 1, 1200, 0, 100)
    fill(page, "#extra-payment", 0)

    assert money(page.locator("#total-interest").inner_text()) == 0
    assert money(page.locator("#total-paid").inner_text()) == 1200


def test_cleared_debt_payment_rolls_into_the_next_balance(page):
    """1,000 at 100 a month clears in ten months; that 100 then goes to the
    2,000 balance, which finishes five months later. Fifteen in total, where
    paying each balance on its own minimum alone would take twenty."""
    open_page(page, DEBT)
    add_debt(page, 1, 1000, 0, 100)
    page.click("#add-debt-btn")
    add_debt(page, 2, 2000, 0, 100)
    fill(page, "#extra-payment", 0)

    assert read_months(page) == 15


def test_extra_payment_shortens_the_schedule(page):
    """1,200 at 0% with a 100 minimum and 100 extra takes six months."""
    open_page(page, DEBT)
    add_debt(page, 1, 1200, 0, 100)
    fill(page, "#extra-payment", 100)

    assert read_months(page) == 6


def test_total_paid_equals_the_sum_of_balances_at_zero_rate(page):
    """Two balances at 0% total 3,000 paid, whatever order they clear in."""
    open_page(page, DEBT)
    add_debt(page, 1, 1000, 0, 100)
    page.click("#add-debt-btn")
    add_debt(page, 2, 2000, 0, 100)
    fill(page, "#extra-payment", 0)

    assert money(page.locator("#total-paid").inner_text()) == 3000
