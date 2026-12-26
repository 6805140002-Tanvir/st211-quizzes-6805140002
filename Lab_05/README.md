# Lab 05 – Parameterized and Data-Driven Testing

## 1. Introduction

This lab focuses on testing different input values efficiently with Python and pytest. It explores parameterized tests, multiple parameter combinations, custom test IDs, fixture configurations, and external test data stored in JSON and CSV files.

## 2. Objectives

- Apply parameterization in pytest.
- Test different values using one test function.
- Combine parameters to cover multiple input combinations.
- Assign meaningful names to test cases.
- Configure fixtures with different parameters.
- Read test information from JSON and CSV files.
- Practice data-driven testing.

## 3. Folder Organization

```text
Lab-05/
│
├── README.md
├── discount.py
├── logins.csv
├── mathutils.py
├── test_browsers.py
├── test_cases.json
├── test_csv_driven.py
├── test_custom_ids.py
├── test_data_driven.py
├── test_default_ids.py
├── test_discount.py
├── test_discount_errors.py
├── test_factorial.py
├── test_multi.py
├── test_param.py
├── test_param_fixture.py
├── test_param_ids.py
├── test_param_marks.py
└── validate.py
```

## 4. File Overview

| File | Purpose |
|---|---|
| `mathutils.py` | Provides even-number and factorial functions. |
| `test_param.py` | Checks even and odd values through parameterization. |
| `test_factorial.py` | Verifies factorial results. |
| `test_multi.py` | Tests different combinations of parameters. |
| `discount.py` | Handles discount calculations. |
| `test_discount.py` | Checks discount calculation scenarios. |
| `test_discount_errors.py` | Tests invalid discount inputs. |
| `test_default_ids.py` | Shows automatically assigned test IDs. |
| `test_custom_ids.py` | Creates descriptive test case names. |
| `test_param_ids.py` | Assigns individual IDs with `pytest.param()`. |
| `test_param_marks.py` | Demonstrates expected failures with xfail. |
| `test_param_fixture.py` | Tests fixtures with multiple parameters. |
| `test_browsers.py` | Checks different browser configurations. |
| `test_cases.json` | Contains external JSON test information. |
| `test_data_driven.py` | Uses JSON data in automated tests. |
| `logins.csv` | Stores login testing information. |
| `validate.py` | Provides login validation functionality. |
| `test_csv_driven.py` | Performs automated tests using CSV data. |

## 5. Lab Exercises

### Exercise 1 – Basic Parameterization

Introduced `@pytest.mark.parametrize` to run several test cases through one function.

**Main activities:**
- Checking even and odd numbers.
- Testing factorial calculations.
- Comparing input values with expected results.
- Running each test case independently.

### Exercise 2 – Multiple Parameters

Explored how different parameters can be combined to test several input combinations.

**Main activities:**
- Using multiple `@pytest.mark.parametrize` decorators.
- Practicing cross-product testing.
- Checking discount calculations.
- Handling invalid values with `pytest.raises()`.
- Comparing stacked decorators with tuple-based parameters.

### Exercise 3 – Test IDs and Expected Failures

Focused on making test reports easier to read and understand.

**Main activities:**
- Using automatically generated test IDs.
- Creating custom IDs with `ids=`.
- Assigning names through `pytest.param()`.
- Applying `pytest.mark.xfail`.
- Understanding XFAIL and XPASS results.

### Exercise 4 – Parameterized Fixtures

Used parameterized fixtures to test different configurations automatically.

**Main activities:**
- Configuring fixtures with `params=...`.
- Accessing values through `request.param`.
- Testing different database configurations.
- Checking multiple browser settings.
- Using `yield` for setup and cleanup.
- Understanding parameterized tests versus parameterized fixtures.

### Exercise 5 – Data-Driven Testing

Practiced keeping test data separate from the actual testing logic by using external files.

**JSON Testing**
- Preparing test datasets in JSON format.
- Reading information with Python's `json` module.
- Running parameterized tests with external JSON data.

**CSV Testing**
- Creating CSV datasets.
- Reading records with `csv.DictReader()`.
- Converting values into suitable data types.
- Testing login validation with multiple datasets.

## 6. Important Testing Techniques

| Technique | Application |
|---|---|
| `@pytest.mark.parametrize` | Tests multiple inputs with one function. |
| Stacked parameterization | Generates combinations of different values. |
| `ids=` | Provides readable names for test cases. |
| `pytest.param()` | Customizes individual test cases. |
| `pytest.mark.xfail` | Identifies tests expected to fail. |
| `fixture(params=...)` | Runs tests with different fixture settings. |
| JSON / CSV | Stores external data for testing. |

## 7. Requirements

The following software is needed:

- Python 3
- pytest

Install pytest using:

```bash
pip install pytest
```

## 8. Commands for Running Tests

Run the entire project:

```bash
pytest -v
```

Run basic parameterization:

```bash
pytest test_param.py test_factorial.py -v
```

Run multiple parameter tests:

```bash
pytest test_multi.py test_discount.py test_discount_errors.py -v
```

Run test ID examples:

```bash
pytest test_default_ids.py test_custom_ids.py test_param_ids.py test_param_marks.py -v
```

Run parameterized fixtures:

```bash
pytest test_param_fixture.py test_browsers.py -v
```

Run JSON and CSV testing:

```bash
pytest test_data_driven.py test_csv_driven.py -v
```

## 9. Final Test Results

The complete test suite was executed using `pytest -v`.

| Result | Count |
|---|---:|
| Passed | 57 |
| Failed | 0 |
| Skipped | 0 |
| XFailed | 1 |
| **Total** | **58** |

**Actual Test Result:** 57 passed, 1 xfailed.

The expected failure was intentional and used to demonstrate how pytest handles a test that is known to fail.

## 10. Conclusion

Lab 05 was completed successfully. The exercises provided practical experience with parameterized testing, multiple input combinations, custom test IDs, fixture configurations, and external JSON and CSV datasets. These methods help make testing more organized, reduce repeated code, and improve overall test coverage and readability.
