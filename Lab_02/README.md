# Lab 2 – Writing Effective Test Cases

## Overview

This lab focuses on writing effective and reliable automated test cases using Python and pytest. It demonstrates how to organize tests, test different input conditions, and improve test independence.

## Learning Objectives

- Apply the Arrange, Act, Assert (AAA) testing pattern.
- Make tests independent.
- Test edge cases and boundary values.
- Write descriptive test names.
- Perform positive and negative testing.

## 3. Directory Overview

The following files are included in this lab:

```text
Lab-02/
│
├── README.md
├── bank.py
├── grades.py
├── validators.py
├── test_bank.py
├── test_grades.py
├── test_bad_example.py
├── test_dependent.py
├── test_independent.py
├── test_named.py
├── test_positive.py
└── test_negative.py
```

## 4. Source and Test Files

| File | Description |
|---|---|
| `bank.py` | Contains bank account operations. |
| `grades.py` | Contains grading system functions. |
| `validators.py` | Contains input validation functions. |
| `test_bank.py` | Tests bank account operations. |
| `test_grades.py` | Tests grading and boundary conditions. |
| `test_bad_example.py` | Demonstrates poorly designed test cases. |
| `test_dependent.py` | Demonstrates dependent tests. |
| `test_independent.py` | Demonstrates independent test cases. |
| `test_named.py` | Demonstrates descriptive test names. |
| `test_positive.py` | Tests valid inputs and positive scenarios. |
| `test_negative.py` | Tests invalid inputs and negative scenarios. |

## 5. Practical Activities

The exercises in this lab involve:

1. **AAA Testing:** Applying Arrange, Act, and Assert to bank account operations.
2. **Test Independence:** Understanding how shared state can affect test execution.
3. **Boundary Testing:** Checking grading functions with different boundary values.
4. **Test Naming:** Creating meaningful names that explain each test's purpose.
5. **Input Validation:** Checking valid and invalid email and age values.

### Concepts Applied

- **AAA Pattern:** Dividing test cases into three clear stages.
- **Independent Tests:** Making sure tests can execute separately without affecting others.
- **Boundary Values:** Checking inputs at the limits of accepted conditions.
- **Descriptive Names:** Making test functions easier to identify.
- **Positive Testing:** Confirming that valid inputs produce expected results.
- **Negative Testing:** Checking how the program responds to invalid inputs.

## 6. Environment Setup

**Required software:**
- Python 3
- pytest

Install pytest through the terminal:

```bash
pip install pytest
```

## 7. Test Commands

Use the following commands to execute the test files.

**Run every test:**

```bash
pytest -v
```

**Execute positive test cases:**

```bash
pytest test_positive.py -v
```

**Execute negative test cases:**

```bash
pytest test_negative.py -v
```

**Run positive and negative tests together:**

```bash
pytest test_positive.py test_negative.py -v
```

## 8. Test Execution Results

The complete test suite finished successfully.

| Test Summary | Result |
|---|---:|
| Passed | 23 |
| Failed | 0 |
| Total | 23 |

```text
23 passed
```

## Conclusion

This lab provided practical experience in designing effective test cases, improving test independence, checking boundary conditions, writing descriptive test names, and validating both valid and invalid inputs.
