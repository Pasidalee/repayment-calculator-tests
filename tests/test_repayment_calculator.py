import pytest

from pages.repayment_calculator_page import RepaymentCalculatorPage
from test_data.repayment_cases import (
    VALID_REPAYMENT_CASES,
    EDGE_CASES,
)
from utils.calculator_logic import calculate_loan_repayment


def normalize_currency(value: str) -> float:
    return float(
        value.replace("$", "")
        .replace(",", "")
        .strip()
    )


def setup_calculator(
    calculator: RepaymentCalculatorPage,
    case: dict[str, str],
) -> None:

    (
        calculator
        .set_loan_amount(case["loan_amount"])
        .set_interest_rate(case["interest_rate"])
        .set_compound(case["compound"])
        .set_payback(case["pay_back"])
        .select_fixed_term_repayment()
        .set_term_years(case["loan_term_years"])
        .set_term_months(case["loan_term_months"])
        .click_calculate()
    )


@pytest.mark.parametrize(
    "case",
    VALID_REPAYMENT_CASES,
    ids=[case["name"] for case in VALID_REPAYMENT_CASES]
)
def test_valid_repayment_calculation(
    repayment_calculator: RepaymentCalculatorPage,
    case: dict[str, str],
):
    case = VALID_REPAYMENT_CASES[0]

    expected_monthly, expected_total, expected_interest = (
        calculate_loan_repayment(
            loan_amount=float(case["loan_amount"]),
            annual_rate=float(case["interest_rate"]),
            years=int(case["loan_term_years"]),
            months=int(case["loan_term_months"]),
        )
    )

    setup_calculator(repayment_calculator, case)

    assert normalize_currency(
        repayment_calculator.get_monthly_payment()
    ) == expected_monthly

    assert normalize_currency(
        repayment_calculator.get_total_payment()
    ) == expected_total

    assert normalize_currency(
        repayment_calculator.get_total_interest()
    ) == expected_interest


@pytest.mark.parametrize(
    "case",
    [
        case for case in EDGE_CASES
        if "expected_error" in case
    ],
    ids=[
        case["name"]
        for case in EDGE_CASES
        if "expected_error" in case
    ],
)
def test_invalid_loan_inputs(
    repayment_calculator: RepaymentCalculatorPage,
    case: dict[str, str],
):
    setup_calculator(repayment_calculator, case)

    assert repayment_calculator.get_error_message() == (
        case["expected_error"]
    )


def test_zero_interest_rate(
    repayment_calculator: RepaymentCalculatorPage,
):
    case = next(
        case for case in EDGE_CASES
        if case["name"] == "zero_interest_rate"
    )

    expected_monthly, expected_total, expected_interest = (
        calculate_loan_repayment(
            loan_amount=float(case["loan_amount"]),
            annual_rate=float(case["interest_rate"]),
            years=int(case["loan_term_years"]),
            months=int(case["loan_term_months"]),
        )
    )

    setup_calculator(repayment_calculator, case)

    assert normalize_currency(
        repayment_calculator.get_monthly_payment()
    ) == expected_monthly

    assert normalize_currency(
        repayment_calculator.get_total_payment()
    ) == expected_total

    assert normalize_currency(
        repayment_calculator.get_total_interest()
    ) == expected_interest
