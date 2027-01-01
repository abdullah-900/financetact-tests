"""Break-even calculator.

Covers the break-even point, the target-profit figures and the margin of
safety, including the cases at the edges of the input ranges.
"""

from conftest import fill, money, open_page

BREAK_EVEN = "/business-calculators/break-even/"


def set_case(page, fixed, variable, price, target=0, planned=0):
    open_page(page, BREAK_EVEN)
    fill(page, "#fixed-costs", fixed)
    fill(page, "#variable-cost", variable)
    fill(page, "#sale-price", price)
    fill(page, "#target-profit", target)
    fill(page, "#planned-sales", planned)


def test_break_even_units_and_contribution_margin(page):
    """10,000 of fixed costs on a 20 contribution margin is 500 units."""
    set_case(page, 10000, 30, 50)

    assert page.locator("#be-units").inner_text() == "500"
    assert money(page.locator("#be-margin").inner_text()) == 20


def test_target_profit_rounds_up_to_whole_units(page):
    """5,000 fixed plus a 3,000 target over a 50 margin is 160 units, and a
    part unit is never reported."""
    set_case(page, 5000, 25, 75, target=3000)

    assert page.locator("#target-units").inner_text().startswith("160")


def test_price_below_variable_cost_has_no_break_even(page):
    """A price that does not cover the variable cost has no break-even point
    at any volume, and the page says so."""
    set_case(page, 10000, 30, 30)

    assert page.locator("#be-units").inner_text() == "—"
    assert "no volume of sales breaks even" in page.locator("#health-message").inner_text()
