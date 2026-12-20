import re
from playwright.sync_api import Page, expect


def test_add_product_to_cart_and_cancel_checkout(page: Page) -> None:
    page.goto("https://www.saucedemo.com/")

    page.get_by_placeholder("Username").fill("standard_user")
    page.get_by_placeholder("Password").fill("secret_sauce")
    page.get_by_role("button", name="Login").click()

    expect(page).to_have_url(re.compile(r"/inventory\.html$"))
    expect(page.get_by_text("Products", exact=True)).to_be_visible()

    page.get_by_text("Sauce Labs Backpack", exact=True).click()

    expect(page).to_have_url(re.compile(r"/inventory-item\.html\?id=4$"))
    expect(page.get_by_role("button", name="Back to products")).to_be_visible()
    expect(page.get_by_text("Sauce Labs Backpack", exact=True)).to_be_visible()
    expect(page.get_by_text(re.compile(r"^\$\d+\.\d{2}$"))).to_be_visible()

    page.get_by_role("button", name="Add to cart").click()
    expect(page.get_by_role("button", name="Remove")).to_be_visible()

    cart_button = page.get_by_role("button", name=re.compile(r"^Cart, [1-9]\d* items?$"))
    expect(cart_button).to_be_visible()
    cart_button.click()

    expect(page).to_have_url(re.compile(r"/cart\.html$"))
    expect(page.get_by_text("Your Cart", exact=True)).to_be_visible()
    expect(page.get_by_text("Sauce Labs Backpack", exact=True)).to_be_visible()
    expect(
        page.get_by_role("main").get_by_text(re.compile(r"^\$(?!0+(?:\.00)?$)\d+\.\d{2}$"))
    ).to_be_visible()

    page.get_by_role("button", name="Checkout").click()
    expect(page).to_have_url(re.compile(r"/checkout-step-one\.html$"))
    expect(page.get_by_text("Checkout: Your Information", exact=True)).to_be_visible()

    page.get_by_role("button", name="Cancel").click()
    expect(page).to_have_url(re.compile(r"/cart\.html$"))
    expect(page.get_by_text("Your Cart", exact=True)).to_be_visible()