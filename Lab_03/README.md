# Lab 03 – Pytest Testing

## 1. Overview

This lab demonstrates Python testing using pytest. It covers assertions, collections, floating-point comparisons, conditional testing, test markers, skipped tests, expected failures, and a Shopping Cart application.

## 2. Learning Objectives

- Understand different pytest assertions.
- Test lists, dictionaries, and collections.
- Compare floating-point values using pytest.
- Apply conditional testing and test markers.
- Understand skipped tests, XFail, and XPass.
- Test application functionality using pytest.

## 3. Project Files

The folder contains the following Python modules and configuration file:

```text
Lab-03/
│
├── README.md
├── pytest.ini
├── shopping.py
├── test_assertions.py
├── test_collections.py
├── test_conditional.py
├── test_floats.py
├── test_markers.py
├── test_shopping.py
├── test_skips.py
├── test_strict.py
└── test_xfail.py
```

## 4. File Reference

| File | Purpose |
|---|---|
| `pytest.ini` | Stores pytest settings and test markers. |
| `shopping.py` | Contains the ShoppingCart application. |
| `test_assertions.py` | Checks different assertion methods. |
| `test_collections.py` | Tests lists, dictionaries, and sets. |
| `test_conditional.py` | Shows conditional test execution. |
| `test_floats.py` | Checks floating-point comparisons. |
| `test_markers.py` | Demonstrates smoke, slow, and regression markers. |
| `test_shopping.py` | Checks ShoppingCart functionality. |
| `test_skips.py` | Demonstrates skipped test cases. |
| `test_strict.py` | Demonstrates strict test behavior. |
| `test_xfail.py` | Covers expected failures and unexpected passes. |

## 5. Practical Work and Concepts

The lab includes several testing techniques:

1. **Assertions:** Checking equality, inequality, comparisons, membership, Boolean values, and None.
2. **Collections:** Working with lists, dictionaries, sorting, and set operations.
3. **Floating-Point Values:** Using `pytest.approx()` to compare decimal numbers.
4. **Conditional Execution:** Skipping tests when specific conditions are not satisfied.
5. **Test Markers:** Separating tests into smoke, slow, and regression groups.
6. **Skipped Tests:** Excluding tests for unavailable or unfinished features.
7. **XFail and XPass:** Identifying expected failures and unexpected passes.
8. **Shopping Cart:** Verifying item addition, item count, and total price calculations.

## 6. Shopping Cart Module

The `shopping.py` file implements a `ShoppingCart` class with three main methods:

| Method | Function |
|---|---|
| `add(name, price)` | Adds a product to the cart. |
| `total()` | Calculates the combined price. |
| `count()` | Returns the number of products. |

The `test_shopping.py` module contains test cases for these operations.

## 7. Requirements

To complete the practical, the following are needed:

- Python 3
- pytest

Install pytest with:

```bash
pip install pytest
```

## 8. Executing Test Cases

**Run the entire test suite:**

```bash
pytest -v
```

**Run tests according to their markers:**

```bash
pytest -m smoke -v
pytest -m slow -v
pytest -m regression -v
```

## 9. Test Results

The test execution produced the following results:

| Test Status | Count |
|---|---:|
| Passed | 22 |
| Skipped | 1 |
| XFailed | 1 |
| XPassed | 1 |
| **Total** | **25** |

### Understanding the Results

- **Passed:** Tests finished successfully.
- **Skipped:** Tests were intentionally not executed.
- **XFailed:** Tests failed as expected.
- **XPassed:** Tests passed even though a failure was expected.

## 10. Conclusion

This lab provided practical experience with pytest and different testing techniques. It demonstrated how to write, organize, execute, and manage automated tests to improve software quality and reliability.
