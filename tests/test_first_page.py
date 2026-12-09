from playwright.sync_api import Page,expect
def test_login(page: Page):
    page.goto("https://the-internet.herokuapp.com/login?utm_source=chatgpt.com")
    page.locator("#username").fill("tomsmith")
    page.locator("#password").fill("SuperSecretPassword!")
    page.locator('button[type="submit"]').click()

    expect(page.locator("#flash")).to_contain_text(
        "You logged into a secure area!")

    cooky = page.context.cookies()
    for cookie in cooky:
        print(f"Cookie Name: {cookie['name']}, Cookie Value: {cookie['value']}")

    page.context.storage_state(path="auth.json")


def test_reuse_auth(browser):
    context = browser.new_context(
        storage_state="auth.json"
    )

    page = context.new_page()

    page.goto("https://the-internet.herokuapp.com/secure")

    expect(page.locator("h2")).to_have_text("Secure Area")
    expect(page.locator('a[href="/logout"]')).to_be_visible()

    page.reload()
    expect(page.locator("h2")).to_have_text("Secure Area")
    expect(page.locator('a[href="/logout"]')).to_be_visible()


def test_logout_session(page: Page):
    page.goto("https://the-internet.herokuapp.com/login")

    # Login
    page.locator("#username").fill("tomsmith")
    page.locator("#password").fill("SuperSecretPassword!")
    page.locator('button[type="submit"]').click()

    expect(page.locator("#flash")).to_contain_text(
        "You logged into a secure area!"
    )

    # Logout
    page.locator('a[href="/logout"]').click()

    expect(page.locator("#flash")).to_contain_text(
        "You logged out of the secure area!"
    )

    # Try accessing the protected page again
    page.goto("https://the-internet.herokuapp.com/secure")

    # Verify redirection to login
    expect(page).to_have_url(
        "https://the-internet.herokuapp.com/login"
    )
    expect(page.locator("#username")).to_be_visible()



def test_expired_session(page: Page):
    page.goto("https://the-internet.herokuapp.com/login")

    # Login
    page.locator("#username").fill("tomsmith")
    page.locator("#password").fill("SuperSecretPassword!")
    page.locator('button[type="submit"]').click()

    # Verify successful login
    expect(page.locator("h2")).to_have_text("Secure Area")

    # Simulate session expiration
    page.context.clear_cookies()

    # Access protected page
    page.goto("https://the-internet.herokuapp.com/secure")

    # Verify redirection to login
    expect(page).to_have_url(
        "https://the-internet.herokuapp.com/login"
    )
    expect(page.locator("#username")).to_be_visible()


    





    