"""Invoice generator.

Covers the subtotal, tax and total rows, which have to agree with the line
items above them for every tax rate.
"""

from conftest import fill, money, open_page

INVOICE = "/tools-generators/invoice/"


def line(page, description, quantity, price):
    fill(page, ".item-desc", description)
    fill(page, ".item-qty", quantity)
    fill(page, ".item-price", price)


def read_totals(page):
    return (
        money(page.locator("#preview-subtotal").inner_text()),
        money(page.locator("#preview-tax-amount").inner_text()),
        money(page.locator("#preview-total").inner_text()),
    )


def test_subtotal_and_tax_match_the_line_items(page):
    """Two units at 500 with 10% tax: 1,000.00, 100.00, 1,100.00."""
    open_page(page, INVOICE)
    line(page, "Consulting", 2, 500)
    fill(page, "#tax-rate", 10)

    subtotal, tax, total = read_totals(page)
    assert subtotal == 1000.00
    assert tax == 100.00
    assert total == 1100.00


def test_zero_tax_leaves_total_equal_to_subtotal(page):
    """With no tax the subtotal and the total are the same number."""
    open_page(page, INVOICE)
    line(page, "Consulting", 2, 500)
    fill(page, "#tax-rate", 0)

    subtotal, tax, total = read_totals(page)
    assert subtotal == 1000.00
    assert tax == 0.00
    assert total == 1000.00


def test_quantity_multiplies_price(page):
    """Three units at 250 is 750 before tax."""
    open_page(page, INVOICE)
    line(page, "Design", 3, 250)
    fill(page, "#tax-rate", 0)

    subtotal, _, total = read_totals(page)
    assert subtotal == 750.00
    assert total == 750.00


def test_eight_percent_tax_rounds_to_cents(page):
    """8% on 49.00 is 3.92, a rate that does not divide into whole cents."""
    open_page(page, INVOICE)
    line(page, "Coffee beans", 2, 24.50)
    fill(page, "#tax-rate", 8)

    subtotal, tax, total = read_totals(page)
    assert subtotal == 49.00
    assert tax == 3.92
    assert total == 52.92
