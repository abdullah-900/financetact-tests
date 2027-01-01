"""Mortgage payment calculator.

Covers how the payment responds to the interest rate, including the range of
values the rate field can be given.
"""

from conftest import choose, fill, money, open_page

MORTGAGE = "/loan-calculators/mortgage/"


def payment_for_rate(page, rate):
    open_page(page, MORTGAGE)
    fill(page, "#home-price", 400000)
    fill(page, "#down-payment-pct", 20)
    choose(page, "#loan-term", "30")
    fill(page, "#interest-rate", rate)
    return money(page.locator("#total-payment").inner_text())


def test_negative_rate_shows_an_explanation(page):
    """A rate below zero is not a real input, so the page says what it used
    instead of calculating with it."""
    payment_for_rate(page, -1)
    message = page.locator("#health-message").inner_text()
    assert "cannot be negative" in message.lower()


def test_negative_rate_matches_zero_rate_payment(page):
    """The payment at -1% equals the payment at 0%, so the number used is the
    one the page explains."""
    negative = payment_for_rate(page, -1)
    zero = payment_for_rate(page, 0)
    assert negative == zero


def test_higher_rate_costs_more_each_month(page):
    """6.5% costs more per month than 0%."""
    cheap = payment_for_rate(page, 0)
    dear = payment_for_rate(page, 6.5)
    assert dear > cheap


def test_decimal_rate_is_honoured(page):
    """6.5% costs more than 6%, so the field is read as a decimal."""
    six = payment_for_rate(page, 6)
    six_and_a_half = payment_for_rate(page, 6.5)
    assert six_and_a_half > six
