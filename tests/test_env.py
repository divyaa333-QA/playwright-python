import os
from playwright.sync_api import Page, expect

def test_envi(page: Page):

    app_url = os.getenv("APP_URL")
    page.goto(app_url)
    expect(page).to_have_title("BlazeDemo")
    print("APplication url:, app_url")