# Lab 1 – Testing Fundamentals

## Overview

This lab introduces the fundamentals of automated software testing using Python and pytest. It covers writing test functions, using assertions, testing calculator functions, understanding test results, and handling exceptions.

## Learning Objectives

- Set up a Python environment and install pytest.
- Write and execute automated test functions.
- Understand assertions and test results.
- Apply the Arrange, Act, Assert (AAA) testing pattern.
- Identify and fix failing tests.
- Test exceptions using `pytest.raises()`.
- Practise pytest commands for debugging and test execution.

## 3. Repository Layout

```text
Lab-01/
├── README.md
├── calculator.py
├── test_calculator.py
├── test_exceptions.py
├── test_failing.py
├── test_first.py
└── test_output.py
```

## 4. File Guide

| File | Function |
|---|---|
| `calculator.py` | Contains basic calculator functions. |
| `test_calculator.py` | Tests calculator functions using the AAA pattern. |
| `test_exceptions.py` | Tests exception handling. |
| `test_failing.py` | Demonstrates failing tests and corrections. |
| `test_first.py` | Tests arithmetic, strings, and lists. |
| `test_output.py` | Demonstrates print output during testing. |

## 5. Topics Practiced

- **Basic Testing:** Creating and executing test functions with pytest.
- **Assertions:** Using Python assert statements to check expected values.
- **AAA Pattern:** Dividing tests into Arrange, Act, and Assert stages.
- **Test Failures:** Recognizing and fixing unsuccessful test cases.
- **Exception Testing:** Checking expected errors with `pytest.raises()`.
- **Test Output:** Displaying printed messages during execution.

## 6. Requirements and Installation

The following tools are required:

- Python 3
- pytest

Install pytest using:

```bash
pip install pytest
```

## 7. Test Execution

Commands used during the practical:

**Run the complete test suite**
```bash
pytest -v
```

**Execute calculator tests**
```bash
pytest test_calculator.py -v
```

**Display printed output**
```bash
pytest test_output.py -s
```

**Run an individual test case**
```bash
pytest test_first.py::test_addition -v
```

## 8. Test Results

All 12 automated tests passed successfully.

```text
12 passed
```

## Conclusion

Through this lab, I gained practical experience with automated software testing using pytest. I learned how to write test cases, verify expected results, identify failures, test exceptions, and execute a complete test suite.
