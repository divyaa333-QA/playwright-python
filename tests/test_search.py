from playwright.sync_api import Page, expect
class TestProdSearch:
    def test_search_product(self, page: Page):
        page.goto("https://automationexercise.com/?utm_source=chatgpt.com")
        page.get_by_role("link", name = "Products").click()
        page.get_by_role("link", name="Products").click()

        print("Current URL:", page.url)
        print("Page title:", page.title())
        print("Search inputs:", page.locator("input").count())
        page.locator("#submit_search").click()
        expect(page.get_by_text("Searched Products")).to_be_visible()

        product = page.locator(".features_items.productinfo p")
        expect(product).not_to_have_count(0)
        for prod in product.all():
            name = prod.inner_text().strip()
            print(name)
            assert "top" in name.lower(), f"Unexpected product name: {name}"

            

       