
import pytest
from playwright.sync_api import Page
from utils.screenshot import capture_screenshot


@pytest.fixture
def login_page_setup(page: Page):

    # Setup
    page.goto(
    "https://the-internet.herokuapp.com/login",
    wait_until="domcontentloaded"
)   
    yield page

    # Teardown
    print("Login test execution completed")



@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):

    outcome = yield
    report = outcome.get_result()

    # Capture screenshot only when test execution fails
    if report.when == "call" and report.failed:

        page = item.funcargs.get("page")

        if page:
            screenshot_path = capture_screenshot(
                page,
                item.name
            )

            print(f"Screenshot saved: {screenshot_path}")



@pytest.fixture
def flight_data():
    return [
        {"from_city": "Paris", "to_city": "London"},
        {"from_city": "Boston", "to_city": "Rome"},
        {"from_city": "Portland", "to_city": "Dublin"}
    ]

@pytest.fixture
def page(browser):
    context = browser.new_context()
    context.tracing.start(screenshots=True, snapshots=True, sources=True)
    page = context.new_page()
    yield page

    context.tracing.stop(path="trace.zip")
    context.close()
