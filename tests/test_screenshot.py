from playwright.sync_api import Page


def test_screenshot_failure(page: Page):

    page.goto("https://the-internet.herokuapp.com/login")

    assert False, "Testing automatic screenshot capture"