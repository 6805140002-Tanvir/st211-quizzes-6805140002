# Lab 07 – Code Coverage and Testing Quality

## 1. Introduction

This lab explores how code coverage can be used to evaluate the effectiveness of software testing. With Python, pytest, and pytest-cov, we measured which parts of the program were executed and identified areas that needed additional test cases.

The activities covered statement coverage, branch coverage, report generation, coverage configuration, and the importance of writing meaningful test assertions.

## 2. Objectives

- Set up pytest and the pytest-cov extension.
- Measure code execution using coverage reports.
- Find statements that are not covered by tests.
- Compare statement coverage with branch coverage.
- Configure coverage limits and reporting options.
- Understand why a high coverage percentage does not always indicate reliable testing.

## 3. Project Structure

```text
Lab-07/
│
├── .coveragerc
├── README.md
├── access.py
├── shipping.py
├── test_access_complete.py
├── test_access_weak.py
├── test_misleading.py
├── test_shipping.py
├── test_shipping_complete.py
└── utils.py
```

## 4. Description of Files

| File | Purpose |
|---|---|
| `access.py` | Implements user access control logic. |
| `shipping.py` | Calculates shipping charges and free shipping conditions. |
| `utils.py` | Shows how specific code can be excluded from coverage. |
| `test_access_complete.py` | Checks different access control scenarios. |
| `test_access_weak.py` | Shows the limitations of incomplete branch testing. |
| `test_misleading.py` | Demonstrates a test that does not properly validate program behavior. |
| `test_shipping.py` | Covers standard and express shipping calculations. |
| `test_shipping_complete.py` | Tests additional shipping cases and invalid inputs. |
| `.coveragerc` | Contains the settings used for coverage measurement. |

## 5. Lab Activities

### Step 1 – Environment Setup and Initial Coverage

A virtual environment was created, and the required testing packages were installed.

**Create a virtual environment:**

```bash
python3 -m venv venv
```

**Activate the environment:**

```bash
source venv/bin/activate
```

**Install the dependencies:**

```bash
pip install pytest pytest-cov
```

**Verify the installation:**

```bash
pytest --version
```

The initial coverage command produced an unrecognized argument error. After checking the installation, the tests were successfully executed using `python -m pytest`.

**Run the first shipping tests:**

```bash
python -m pytest --cov=shipping test_shipping.py
```

**Result:**
- 2 tests passed.
- 11 statements were measured.
- 3 statements were not covered.
- Overall coverage was 73%.

### Step 2 – Examining Coverage Reports

The terminal report was used to locate the statements that had not been executed.

**Display uncovered line numbers:**

```bash
python -m pytest --cov=shipping --cov-report=term-missing test_shipping.py
```

**Result:**

| Module | Statements | Missing | Coverage | Missing Lines |
|---|---:|---:|---:|---|
| shipping.py | 11 | 3 | 73% | 3, 11, 17 |

An HTML report was also generated to inspect the coverage results visually.

```bash
python -m pytest --cov=shipping --cov-report=html test_shipping.py
```

**Result:**

```text
Coverage HTML written to dir htmlcov
2 passed
```

Open the generated report:

```bash
open htmlcov/index.html
```

The source code was also checked with:

```bash
cat -n shipping.py
```

The uncovered sections were related to invalid weight input, the additional charge for heavy packages, and free shipping eligibility.

### Step 3 – Improving Coverage

Additional test cases were introduced to cover the previously missed conditions.

The new cases included:

- Invalid shipping weight.
- Heavy package surcharge.
- Free shipping eligibility.
- Standard shipping calculation.
- Express delivery calculation.

**Run the expanded shipping tests:**

```bash
python -m pytest --cov=shipping --cov-report=term-missing test_shipping_complete.py
```

**Result:**

| Module | Statements | Missing | Coverage |
|---|---:|---:|---:|
| shipping.py | 11 | 0 | 100% |

```text
5 passed
100% coverage
```

The additional tests successfully covered all previously uncovered statements.

### Step 4 – Understanding Branch Coverage

This activity used the access control module to examine the difference between statement coverage and branch coverage.

**Run the initial access tests:**

```bash
python -m pytest --cov=access --cov-report=term-missing test_access_weak.py
```

**Result:**

```text
2 passed
access.py: 100% statement coverage
```

Although every statement was executed, not all decision paths were tested.

**Measure branch coverage:**

```bash
python -m pytest --cov=access --cov-branch --cov-report=term-missing test_access_weak.py
```

The initial tests achieved 100% statement coverage, while an intermediate branch coverage run showed 90% with one partially covered branch. After improving the access code and test cases, complete branch coverage was achieved.

**Run the complete access tests:**

```bash
python -m pytest --cov=access --cov-branch --cov-report=term-missing test_access_complete.py
```

**Final result:**

| Module | Statements | Missing | Branches | Partial Branches | Coverage |
|---|---:|---:|---:|---:|---:|
| access.py | 5 | 0 | 2 | 0 | 100% |

```text
4 passed
100% coverage
```

The completed tests covered the different combinations of administrator permissions and account activity.

### Step 5 – Coverage Configuration and Limitations

A `.coveragerc` file was created to keep the coverage settings consistent across test runs.

The configuration included:

- Enabling branch measurement.
- Excluding test files and virtual environments.
- Showing uncovered line numbers.
- Setting the minimum coverage requirement to 80%.
- Specifying the HTML report directory.

**Run the shipping tests using the configuration:**

```bash
python -m pytest --cov=shipping test_shipping_complete.py
```

**Result:**

```text
Required test coverage of 80% reached.
Total coverage: 100%
5 passed
```

The minimum coverage requirement was also checked directly:

```bash
python -m pytest --cov=shipping --cov-fail-under=80 test_shipping_complete.py
```

**Result:**

```text
Required test coverage of 80% reached.
Total coverage: 100%
5 passed
```

#### Misleading Test Example

The `test_misleading.py` file demonstrates that a test can pass without properly checking the expected program behavior.

**Execute the test:**

```bash
python -m pytest --cov=shipping test_misleading.py
```

**Result:**

```text
1 test passed.
Coverage: 58.82% (displayed as 59%).
Coverage threshold failure: the required 80% was not reached.
```

The test assertion passed, but the coverage requirement was not satisfied because only part of the shipping module was executed.

This example shows that coverage measures code execution rather than the correctness of test assertions.

The `utils.py` file also demonstrates how `# pragma: no cover` can exclude selected lines from coverage calculations.

## 6. Important Concepts

| Concept | Explanation |
|---|---|
| Statement Coverage | Checks whether executable statements have been run. |
| Branch Coverage | Checks whether different decision paths have been tested. |
| Terminal Report | Displays coverage results directly in the terminal. |
| HTML Report | Shows covered and uncovered code visually. |
| Coverage Threshold | Sets the minimum required coverage percentage. |
| pytest-cov | Pytest extension for measuring code coverage. |
| `--cov-report=term-missing` | Displays the line numbers that were missed. |
| `--cov-report=html` | Creates a browser-based coverage report. |
| `--cov-branch` | Measures decision branch coverage. |
| `--cov-fail-under=80` | Requires coverage to reach at least 80%. |
| `# pragma: no cover` | Excludes selected code from coverage calculations. |
| `.coveragerc` | Stores reusable coverage configuration settings. |

## 7. Requirements

The following software and tools were used:

- Python 3.13
- pytest
- pytest-cov
- Visual Studio Code or another Python editor

Install the required packages:

```bash
pip install pytest pytest-cov
```

Make sure the virtual environment is activated before executing the tests.

## 8. Running the Tests

**Execute the complete test suite:**

```bash
python -m pytest -v
```

**Run the initial shipping tests:**

```bash
python -m pytest --cov=shipping test_shipping.py
```

**Run the completed shipping tests:**

```bash
python -m pytest --cov=shipping --cov-report=term-missing test_shipping_complete.py
```

**Run the weak access tests:**

```bash
python -m pytest --cov=access --cov-branch --cov-report=term-missing test_access_weak.py
```

**Run the complete access tests:**

```bash
python -m pytest --cov=access --cov-branch --cov-report=term-missing test_access_complete.py
```

**Generate an HTML coverage report:**

```bash
python -m pytest --cov=shipping --cov-report=html test_shipping_complete.py
```

**Open the report:**

```bash
open htmlcov/index.html
```

## 9. Final Test Results

The entire test suite was executed using:

```bash
python -m pytest -v
```

**Actual terminal results:**

| Test File | Result |
|---|---:|
| test_access_complete.py | 4 passed |
| test_access_weak.py | 2 passed |
| test_misleading.py | 1 passed |
| test_shipping.py | 2 passed |
| test_shipping_complete.py | 5 passed |
| **Total** | **14 passed** |

```text
14 passed in 0.01s
```

### Coverage Summary

| Module | Statement Coverage | Branch Coverage |
|---|---:|---:|
| shipping.py | 100% | 100% |
| access.py | 100% | 100% |

The final shipping report showed:

- 11 statements covered.
- 0 missing statements.
- 6 branches.
- 0 partial branches.
- 100% overall coverage.

The complete access tests also achieved 100% coverage.

## 10. Conclusion

This lab provided hands-on experience with measuring code coverage and improving test cases using pytest and pytest-cov. The exercises showed how coverage reports can help locate untested sections and how branch coverage provides a more detailed view of program decisions.

The results also demonstrated that passing tests and high coverage percentages do not automatically guarantee software quality. Tests must include proper assertions and meaningful scenarios to ensure that the program behaves as expected.
