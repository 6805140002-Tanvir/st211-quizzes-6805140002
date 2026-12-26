# Lab 06 – Mocking and Test Doubles

## 1. Introduction

This lab explores the use of mocking techniques in Python testing with pytest. It focuses on replacing actual dependencies with mock objects so that tests can run independently without relying on external services or unpredictable results.

## 2. Learning Goals

- Understand the role of mocks in unit testing.
- Create mock objects and set their return values.
- Replace real dependencies through dependency injection.
- Use `patch()` and `patch.object()` to modify functions and methods during tests.
- Check function calls, arguments, and call counts.
- Simulate errors and retry operations.
- Control time and random values in test cases.
- Learn how `return_value` differs from `side_effect`.

## 3. Project Structure

```text
Lab-06/
│
├── README.md
├── weather.py
├── test_problem.py
├── test_solution_preview.py
├── test_mock_basics.py
├── payment.py
├── test_payment.py
├── test_return_values.py
├── notifications.py
├── test_notifications.py
├── date_utils.py
├── test_date_utils.py
├── test_weather_patch.py
├── test_patch_method.py
├── test_verify_calls.py
├── test_verify_payment.py
├── test_mock_exceptions.py
├── retry.py
├── test_retry.py
├── test_mock_time.py
└── test_side_effect_func.py
```

## 4. File Descriptions

| File | Description |
|---|---|
| `weather.py` | Provides weather descriptions and random temperature values. |
| `test_problem.py` | Shows the limitations of testing with random values. |
| `test_solution_preview.py` | Tests controlled weather results using patches. |
| `test_mock_basics.py` | Introduces Mock objects and their return values. |
| `payment.py` | Handles payment gateway and order operations. |
| `test_payment.py` | Tests payment processing with a mock gateway. |
| `test_return_values.py` | Demonstrates multiple results using side effects. |
| `notifications.py` | Contains email and notification functions. |
| `test_notifications.py` | Checks notifications without sending actual emails. |
| `date_utils.py` | Provides functions related to the current year and report names. |
| `test_date_utils.py` | Demonstrates patching through decorators. |
| `test_weather_patch.py` | Tests weather conditions using decorator patching. |
| `test_patch_method.py` | Uses `patch.object()` on a class method. |
| `test_verify_calls.py` | Checks mock calls, arguments, and call counts. |
| `test_verify_payment.py` | Verifies payment interactions and invalid payment handling. |
| `test_mock_exceptions.py` | Simulates payment gateway errors. |
| `retry.py` | Contains payment retry functionality. |
| `test_retry.py` | Tests retry behavior with side effects. |
| `test_mock_time.py` | Demonstrates mocking the system clock. |
| `test_side_effect_func.py` | Uses functions as dynamic side effects. |

## 5. Lab Activities

### Step 1 – Understanding the Need for Mocking

Explored why depending on real external services can make unit tests difficult and unpredictable.

**Activities:**
- Examining problems caused by random values.
- Testing weather descriptions with changing temperatures.
- Replacing dependencies with `patch()`.
- Comparing unreliable tests with controlled tests.

### Step 2 – Creating Mock Objects

Practiced creating fake objects and controlling how they behave during testing.

**Activities:**
- Creating Mock objects.
- Setting fixed results using `return_value`.
- Adding and accessing mock attributes.
- Applying dependency injection.
- Comparing `return_value` and `side_effect`.
- Returning multiple values through a list.

### Step 3 – Replacing Dependencies

Learned how to temporarily substitute actual functions and methods while running tests.

**Activities:**
- Patching functions with `patch()`.
- Applying patch decorators.
- Using `patch.object()` on class methods.
- Preventing real email operations during testing.
- Patching dependencies in the correct location.

### Step 4 – Checking Mock Interactions

Focused on confirming whether the tested code communicates with its dependencies correctly.

**Activities:**
- Using `assert_called()`.
- Checking single calls with `assert_called_once()`.
- Verifying arguments through `assert_called_with()`.
- Checking exact calls using `assert_called_once_with()`.
- Inspecting the number of calls.
- Using `assert_not_called()` to confirm that unwanted operations do not occur.

### Step 5 – Handling Exceptions and Side Effects

Practiced controlling errors and different outcomes without depending on real external failures.

**Activities:**
- Raising exceptions through `side_effect`.
- Simulating payment gateway problems.
- Testing retry attempts.
- Controlling system time during tests.
- Using functions to generate dynamic side effects.

## 6. Main Techniques

| Technique | Purpose |
|---|---|
| `Mock()` | Creates a substitute object for testing. |
| `return_value` | Defines the result returned by a mock. |
| `side_effect` | Produces exceptions, sequences, or calculated results. |
| `patch()` | Temporarily replaces a dependency. |
| `patch.object()` | Replaces a particular object method or attribute. |
| `assert_called_once_with()` | Checks that a method was called once with specific arguments. |
| `assert_not_called()` | Confirms that a method was never called. |
| `Mock(spec=X)` | Limits a mock to the interface of a specified object. |

## 7. Requirements

The lab requires:

- Python 3
- pytest
- `unittest.mock` (already included in Python's standard library)

Install pytest:

```bash
pip install pytest
```

## 8. Running the Tests

Run all test files:

```bash
pytest -v
```

**Step 1:**

```bash
pytest test_problem.py test_solution_preview.py -v
```

**Step 2:**

```bash
pytest test_mock_basics.py test_payment.py test_return_values.py -v
```

**Step 3:**

```bash
pytest test_notifications.py test_date_utils.py test_weather_patch.py test_patch_method.py -v
```

**Step 4:**

```bash
pytest test_verify_calls.py test_verify_payment.py -v
```

**Step 5:**

```bash
pytest test_mock_exceptions.py test_retry.py test_mock_time.py test_side_effect_func.py -v
```

## 9. Test Results

The complete test suite produced the following results:

| Result | Count |
|---|---:|
| Passed | 23 |
| Failed | 0 |
| Skipped | 0 |
| XFailed | 0 |
| **Total** | **23** |

**Final outcome: 23 passed, with no failures or skipped tests.**

## 10. Conclusion

Lab 06 was completed successfully. The exercises provided practical experience with mock objects, dependency replacement, call verification, exception handling, and side effects. These techniques make unit testing more controlled and help prevent tests from depending on real external services, making the testing process more reliable and efficient.
