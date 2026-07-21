def calculate_loan_repayment(
    loan_amount: float,
    interest_rate: float,
    years: int,
    months: int,
) -> tuple[float, float, float]:
    """
    Calculate loan repayment details.

    Returns:
        monthly_payment,
        total_payment,
        total_interest
    """

    total_months = (years * 12) + months

    monthly_rate = interest_rate / 100 / 12

    if monthly_rate == 0:
        monthly_payment = loan_amount / total_months
    else:
        monthly_payment = (
            loan_amount
            * monthly_rate
            * (1 + monthly_rate) ** total_months
            / ((1 + monthly_rate) ** total_months - 1)
        )

    total_payment = monthly_payment * total_months
    total_interest = total_payment - loan_amount

    return (
        round(monthly_payment, 2),
        round(total_payment, 2),
        round(total_interest, 2),
    )
