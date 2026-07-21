from playwright.sync_api import Locator, Page, expect


class RepaymentCalculatorPage:
    URL = "https://www.calculator.net/repayment-calculator.html"
    TIMEOUT = 15_000

    def __init__(self, page: Page):
        self.page = page

        self.loan_amount_input = page.locator("#cloanamount")
        self.interest_rate_input = page.locator("#cinterestrate")
        self.term_years_input = page.locator('input[name="cyears"]')
        self.term_months_input = page.locator('input[name="cmonths"]')

        self.compound_dropdown = page.locator("#ccompound")
        self.payback_dropdown = page.locator("#cpayback")

        self.fixed_term_radio = page.locator(
            'input[name="cpaybackway"][value="t"]'
        )

        self.calculate_button = page.locator(
            'input[type="submit"][value="Calculate"]'
        )

        self.results_table = page.locator(
            "div.rightresult table"
        )

    def open(self):
        """
        Navigate to repayment calculator page.
        """
        self.page.goto(
            self.URL,
            wait_until="domcontentloaded"
        )

        self.page.set_viewport_size(
            {"width": 1440, "height": 1200}
        )

        expect(
            self.loan_amount_input
        ).to_be_visible(timeout=self.TIMEOUT)

        return self


    def _fill_input(
        self,
        locator: Locator,
        value: str
    ):
        """
        Common input fill action.
        """
        locator.wait_for(
            state="visible",
            timeout=self.TIMEOUT
        )

        locator.scroll_into_view_if_needed()
        locator.fill(value)

        return self


    def set_loan_amount(self, value: str):
        return self._fill_input(
            self.loan_amount_input,
            value
        )


    def set_interest_rate(self, value: str):
        return self._fill_input(
            self.interest_rate_input,
            value
        )


    def set_term_years(self, value: str):
        return self._fill_input(
            self.term_years_input,
            value
        )


    def set_term_months(self, value: str):
        return self._fill_input(
            self.term_months_input,
            value
        )


    def set_compound(self, value: str):
        self.compound_dropdown.select_option(value)
        return self


    def set_payback(self, value: str):
        self.payback_dropdown.select_option(value)
        return self


    def select_fixed_term_repayment(self):
        self.fixed_term_radio.check()
        return self


    def click_calculate(self):
        self.calculate_button.click()
        return self


    def get_result_value(self, label: str) -> str:
        """
        Retrieve result value by table label.
        """

        row = self.results_table.locator("tr").filter(has_text=label)

        expect(row).to_have_count(1, timeout=self.TIMEOUT)

        return (
            row.locator("td")
            .last
            .text_content()
            .strip()
        )


    def get_monthly_payment(self):
        return self.get_result_value("Pay back")


    def get_total_payment(self):
        return self.get_result_value("Total of")


    def get_total_interest(self):
        return self.get_result_value("Interest")


    def get_error_message(self):
        error = self.page.locator("font[color='red']")

        return (
            error.text_content().strip()
            if error.count()
            else ""
        )