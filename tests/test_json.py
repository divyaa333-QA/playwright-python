import json
import pytest
import os
from playwright.sync_api import Page, expect

with open("test_data/flightdata.json", "r", encoding="utf-8") as file:
    testdata = json.load(file)


@pytest.mark.parametrize("city", testdata)
def test_readjson(page: Page, city):
    from_city = city["from_city"]
    to_city = city["to_city"]
    page.goto("https://blazedemo.com/")
    #page.wait_for_load_state("domcontentloaded", 60000)
    expect(page).to_have_title("BlazeDemo")

    page.locator("select[name='fromPort']").select_option(from_city)
    page.locator("select[name='toPort']").select_option(to_city)

    page.get_by_role("button", name="Find Flights").click()

    expect(page.locator("body")).to_contain_text(f"Flights from {from_city} to {to_city}:")


#inject data from conftest.py

def test_flight(page: Page, flight_data):
    for city in flight_data:
        from_city = city["from_city"]
        to_city = city["to_city"]
        page.goto("https://blazedemo.com/")

        page.locator("select[name='fromPort']").select_option(from_city)
        page.locator("select[name='toPort']").select_option(to_city)

        page.get_by_role("button", name="Find Flights").click()

        expect(page.locator("body")).to_contain_text(
            f"Flights from {from_city} to {to_city}:"
        )