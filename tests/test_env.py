import os
from playwright.sync_api import Page, expect

def test_envi(page: Page):

    app_url = os.getenv("APP_URL", "https://www.saucedemo.com/")
    page.goto(app_url)
    expect(page).to_have_title("BlazeDemo")
    print("Application url:", app_url)