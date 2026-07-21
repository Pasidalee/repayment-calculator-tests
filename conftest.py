import pytest
from playwright.sync_api import sync_playwright

from pages.repayment_calculator_page import RepaymentCalculatorPage


@pytest.fixture(scope="function")
def page():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context()
        page = context.new_page()
        yield page
        context.close()
        browser.close()

@pytest.fixture
def repayment_calculator(page) -> RepaymentCalculatorPage:
    return RepaymentCalculatorPage(page).open()