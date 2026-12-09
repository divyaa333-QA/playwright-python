import pytest
from openpyxl import load_workbook
from pathlib import Path
from playwright.sync_api import Page, expect

print("Excel file path:", Path("test_data/login_testdataa.xlsx").resolve())
workbook = load_workbook("test_data/login_testdataa.xlsx")
sheet = workbook.active
testdata = list(sheet.iter_rows(min_row=2, values_only=True))
print("\nLatest Excel data:")
for row in testdata:
    print(row)
print(testdata)

workbook.close()

@pytest.mark.parametrize("TC_ID, Username, Password, Expected", testdata)
def test_excel(page: Page, TC_ID, Username, Password, Expected):
    print(f"\n Testcase: {TC_ID}")
    print(f"Username: {Username}")
    print(f"PAssword: {Password}")

    page.goto("https://the-internet.herokuapp.com/login?utm_source=chatgpt.com")
    page.locator("#username").fill(Username)
    page.locator("#password").fill(Password)
    page.get_by_role("button", name = "Login").click()

    mess = page.locator("#flash")



    print(f"Expected: {Expected}")

    if Expected == "Login successful":
        expect(mess).to_contain_text("You logged into a secure area")

           

