
import json
from pathlib import Path
from utils.logger import logger

import pytest
from pages.login_page import LoginPage
from playwright.sync_api import Page, expect


# Read test data from JSON
data_path = (
    Path(__file__).resolve().parent.parent
    / "test_data"
    / "login_data.json"
)

with open(data_path, "r") as file:
    login_data = json.load(file)


# Positive login test
def test_valid_login(login_page_setup: Page):

    login_page = LoginPage(login_page_setup)

    login_page.login(
        login_data["valid_username"],
        login_data["valid_password"]
    )

    expect(login_page_setup.locator("#flash")).to_contain_text(
        "You logged into a secure area!"
    )


# Negative login tests
@pytest.mark.parametrize(
    "test_case",
    login_data["negative_login_cases"]
)
def test_negative_login(login_page_setup: Page, test_case):

    login_page = LoginPage(login_page_setup)

    login_page.login(
        test_case["username"],
        test_case["password"]
    )

    expect(login_page_setup.locator("#flash")).to_contain_text(
        test_case["expected_message"]
    )

def test_valid_login(login_page_setup: Page):

    logger.info("Starting valid login test")

    login_page = LoginPage(login_page_setup)

    logger.info("Entering valid login credentials")

    login_page.login(
        login_data["valid_username"],
        login_data["valid_password"]
    )

    logger.info("Login action completed")

    expect(login_page_setup.locator("#flash")).to_contain_text(
        "You logged into a secure area!"
    )

    logger.info("Valid login test passed")


def test_login(page):
    # Write your code here
       page.goto("https://www.saucedemo.com/")
       page.get_by_placeholder("Username").fill("standard_user")
       page.get_by_placeholder("Password").fill("secret_sauce")
       page.get_by_role("button", name = "Login").click()
       expect(page).to_have_url("https://www.saucedemo.com/inventory.html")
       expect(page.get_by_role("heading", name = "Products")).to_be_visible()

       expect(page.get_by_text("Sauce Labs Backpack")).to_have_text("Sauce Labs Backpack")
       expect(page.get_by_role("button", name = "Add to cart")).to_be_visible()
       page.get_by_role("button", name = "Add to cart").click()
       expect(page.locator(".shopping_cart_badge")).to_have_text("1")
       page.locator(".shopping_cart_link").click()

       expect(page).to_have_url("https://www.saucedemo.com/cart.html")
       expect(page.locator(".cart_list")).to_have_count(1)

       expect(page.locator(".inventory_item_name")).to_have_text("Sauce Labs Backpack")
       page.get_by_role("button", name = "Checkout").click()


        page.goto("https://www.saucedemo.com/")
        page.get_by_placeholder("Username").fill("standard_user")
        page.get_by_placeholder("Password").fill("wrong_password")
        page.get_by_role("button", name = "Login").click()
        expect(page).to_have_url("https://www.saucedemo.com/")
        expect(page.get_by_text("Epic sadface: Username and password do not match any user in this service")).to_be_visible()


        page.goto("https://www.saucedemo.com/")
    
        page.get_by_role("button", name = "Login").click()
        expect(page.get_by_text("Epic sadface: Username is required")).to_be_visible()


       


    



