# Loan Repayment Calculator - Test Automation

Automated test suite for the Loan Repayment Calculator web application using Python, Pytest, and Playwright.

Application under test:

https://www.calculator.net/repayment-calculator.html

## Tech Stack

- Python
- Pytest
- Playwright Python API

## Project Structure

```
repayment-calculator-tests/
│
├── pages/
│   └── repayment_calculator_page.py     # Page Object Model implementation
│
├── tests/
│   └── test_repayment_calculator.py     # Test cases
│
├── test_data/
│   └── repayment_cases.py               # Test data
│
├── utils/
│   └── calculator_logic.py              # Independent repayment calculation logic
│
├── conftest.py                          # Pytest fixtures
├── requirements.txt                     # Project dependencies
└── README.md
```

## Test Approach

The framework follows the **Page Object Model (POM)** design pattern.

Key design decisions:

- Page locators and browser interactions are separated from test cases.
- Test data is maintained separately from test implementation.
- Common setup is handled using Pytest fixtures.
- Expected repayment values are calculated independently and compared with application results.

## Test Coverage

The test suite covers fixed-term repayment scenarios with:

- Monthly compounding
- Monthly payback frequency

### Valid Scenarios

- Standard loan repayment calculation
- Loan term using years and additional months
- Loan term using months only
- Zero interest rate calculation

### Edge Cases

- Zero loan amount
- Negative loan amount
- Negative interest rate
- Zero loan term

## Prerequisites

Install the following:

- Python 3.11+
- pip

Verify Python installation:

```bash
python --version
```

## Setup Instructions

### 1. Clone the repository

```bash
git clone <repository-url>
```

Navigate to the project directory:

```bash
cd repayment-calculator-tests
```

### 2. Create a virtual environment (optional but recommended)

```bash
python -m venv venv
```

Activate the virtual environment:

**Windows**

```bash
venv\Scripts\activate
```

**macOS/Linux**

```bash
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Install Playwright browsers

```bash
playwright install
```

## Running Tests

Run all tests:

```bash
pytest
```

Run tests with detailed output:

```bash
pytest -v
```

Run a specific test file:

```bash
pytest tests/test_repayment_calculator.py -v
```
