# Lab 01 – Testing Fundamentals and Your First Automated Test

## Overview
This lab introduces the basics of automated testing with Python and pytest. It provides hands-on practice with preparing the testing environment, creating test functions, checking program results, and identifying errors through automated tests.

## Objectives
- Set up Python and pytest for automated testing.
- Create and execute basic test cases.
- Check program behavior using assert statements.
- Understand different pytest testing results.
- Follow the Arrange, Act, and Assert (AAA) approach.
- Test functions and check whether expected errors are raised.

## Tools and Technologies
- Python 3
- pytest
- Visual Studio Code
- Python Virtual Environment (venv)

## Project Structure

```text
Lab_01/
│
├── calculator.py
├── test_first.py
├── test_output.py
├── test_calculator.py
├── test_failing.py
├── test_exceptions.py
│
└── README.md
```

## Environment Setup

1. Create a virtual environment:

```bash
python3 -m venv venv
```

2. Activate the environment:

```bash
source venv/bin/activate
```

3. Install pytest:

```bash
pip install pytest
```

4. Check whether pytest is installed:

```bash
pytest --version
```

## Lab Activities

### Step 1 – Preparing the Testing Environment
- Installed Python and the required packages.
- Created a separate folder for the lab.
- Set up a virtual environment to manage dependencies.
- Installed pytest and checked its version.

### Step 2 – Creating the First Test
- Wrote simple tests for mathematical calculations, strings, and lists.
- Practiced using assert statements to check expected values.
- Learned how pytest identifies test files and functions.

### Step 3 – Understanding Test Output
- Executed tests with different pytest commands.
- Explored the meaning of passed, failed, skipped, error, and expected failure results.
- Used options to display additional details and print messages.
- Practiced executing individual test functions.

### Step 4 – Testing a Calculator Program
- Developed a calculator module with basic arithmetic operations.
- Created test cases for addition, subtraction, multiplication, and division.
- Organized test cases using the AAA approach.

### Step 5 – Identifying and Fixing Test Failures
- Created an incorrect test to observe how pytest reports failures.
- Checked the failure message and corrected the expected result.
- Tested error handling with `pytest.raises()`.
- Verified that division by zero produces the expected exception.

## Running the Tests

Execute the complete test suite:

```bash
pytest -v
```

Run an individual test file:

```bash
pytest test_calculator.py -v
```

Execute one specific test:

```bash
pytest test_first.py::test_addition -v
```

Display print statements:

```bash
pytest -s
```

Display a shorter error report:

```bash
pytest -v --tb=short
```

## Test Results

Pytest displays the results of each test in the terminal.

- **PASSED:** The test produced the expected result.
- **FAILED:** The actual result did not match the expected value.
- **ERROR:** The test encountered an execution problem.
- **SKIPPED:** The test was not executed.
- **XFAIL:** The test failed as expected.

The final summary displays the actual number of passed, failed, and skipped tests.

## Conclusion

Throughout this lab, I gained practical experience with automated testing and learned how pytest helps identify problems in Python programs. I also practiced writing assertions, testing calculator functions, analyzing failures, and checking exceptions. These exercises helped build a basic understanding of how automated testing works.
