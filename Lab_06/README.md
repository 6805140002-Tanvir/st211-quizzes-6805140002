# Lab 06 – Mocking and Test Doubles

## Overview

This exercise focuses on using mocking and test doubles in Python with pytest. It shows how external dependencies can be replaced with mock objects to make unit testing more controlled, consistent, and efficient.

## Learning Goals

After completing this lab, I learned how to:

- Explain the role of mocking in unit testing.
- Build mock objects and assign custom return values.
- Replace actual dependencies through dependency injection.
- Apply `patch()` and `patch.object()` to functions and methods.
- Check whether methods were called and verify their arguments.
- Test error handling and retry behavior.
- Control time and random outputs during testing.
- Identify how `return_value` differs from `side_effect`.

## Project Structure

```text
Lab-06/
│
├── README.md
├── app.py
├── app2.py
├── date_utils.py
├── notifications.py
├── payment.py
├── payment_2.py
├── retry.py
├── return_value_example.py
├── weather.py
│
├── test_date_utils.py
├── test_mock_basics.py
├── test_mock_exceptions.py
├── test_mock_time.py
├── test_notifications.py
├── test_patch_method.py
├── test_patch_method_2.py
├── test_payment.py
├── test_problem.py
├── test_retry.py
├── test_return_value_example.py
├── test_return_values.py
├── test_side_effect_func.py
├── test_solution_preview.py
├── test_verify_calls.py
├── test_verify_payment.py
└── test_weather_patch.py
```

## File Descriptions

| File | Purpose |
|---|---|
| `weather.py` | Provides weather information using random temperatures and descriptions. |
| `test_problem.py` | Shows the limitations of testing with random results. |
| `test_solution_preview.py` | Uses patching to test predictable weather conditions. |
| `test_mock_basics.py` | Introduces Mock objects and their properties. |
| `payment.py` | Handles payment gateway and order processing operations. |
| `test_payment.py` | Checks payment processing with a mocked gateway. |
| `test_return_values.py` | Explores multiple return results using `side_effect`. |
| `return_value_example.py` | Demonstrates a user service connected to a database dependency. |
| `test_return_value_example.py` | Tests username retrieval with a fake database. |
| `notifications.py` | Contains email and notification-related functions. |
| `test_notifications.py` | Checks notification behavior without sending actual emails. |
| `date_utils.py` | Includes functions for obtaining the year and generating report names. |
| `test_date_utils.py` | Demonstrates the use of decorator-based patching. |
| `test_weather_patch.py` | Tests weather functions by replacing dependencies through decorators. |
| `app.py` | Demonstrates importing and using the requests module. |
| `app2.py` | Shows how to import a function directly before patching it. |
| `payment_2.py` | Provides another implementation of the payment gateway. |
| `test_patch_method.py` | Demonstrates replacing class methods with `patch.object()`. |
| `test_patch_method_2.py` | Tests the alternative payment implementation using `patch.object()`. |
| `test_verify_calls.py` | Checks mock interactions, arguments, and call totals. |
| `test_verify_payment.py` | Tests payment calls and invalid payment situations. |
| `test_mock_exceptions.py` | Simulates errors from a payment gateway. |
| `retry.py` | Implements retry handling for failed operations. |
| `test_retry.py` | Checks retry success and failure after repeated attempts. |
| `test_mock_time.py` | Replaces the system clock during testing. |
| `test_side_effect_func.py` | Demonstrates using functions as dynamic side effects. |

## Step 1 – Understanding the Need for Mocking

This section explored how real external dependencies can affect testing performance and reliability.

**Main topics:**
- Problems caused by unpredictable random values.
- Testing weather descriptions with different temperatures.
- Controlling dependencies through `patch()`.
- Comparing unreliable tests with predictable test cases.

## Step 2 – Creating Mock Objects

This section focused on creating mock objects and setting their expected behavior.

**Main topics:**
- Creating Mock objects.
- Setting values with `return_value`.
- Accessing and modifying mock attributes.
- Using dependency injection.
- Comparing `return_value` and `side_effect`.
- Returning multiple values through lists.
- Testing predefined outputs.

## Step 3 – Replacing Dependencies

This section demonstrated how to temporarily substitute real functions and methods during test execution.

**Main topics:**
- Patching functions with `patch()`.
- Applying `patch()` as a decorator.
- Replacing class methods with `patch.object()`.
- Understanding different import approaches when patching.
- Preventing real email operations during testing.
- Patching dependencies at their usage location.
- Testing different payment implementations.

## Step 4 – Checking Mock Interactions

This section covered ways to confirm that the tested code communicates correctly with its dependencies.

**Main topics:**
- Using `assert_called()`.
- Using `assert_called_once()`.
- Checking parameters with `assert_called_with()`.
- Verifying exact calls using `assert_called_once_with()`.
- Counting method calls.
- Using `assert_not_called()` to ensure unwanted operations do not occur.

## Step 5 – Handling Exceptions and Side Effects

This section explored how to simulate failures and control changing results during testing.

**Main topics:**
- Generating exceptions through `side_effect`.
- Testing payment gateway errors.
- Simulating retry operations.
- Mocking system time.
- Using functions to produce dynamic side effects.

## Key Techniques

| Technique | Usage |
|---|---|
| `Mock()` | Creates a substitute object for testing. |
| `return_value` | Defines a fixed result returned by a mock. |
| `side_effect` | Produces exceptions, multiple results, or dynamic outputs. |
| `patch()` | Temporarily substitutes a dependency. |
| `patch.object()` | Replaces a particular object attribute or method. |
| `assert_called_once_with()` | Checks that a method was called once with expected arguments. |
| `assert_not_called()` | Confirms that a method was not executed. |
| `Mock(spec=X)` | Limits a mock to the attributes supported by a specified object. |

## Requirements

The following are needed to complete this lab:

- Python 3
- pytest
- `unittest.mock` (already included in Python's standard library)

To install pytest, run:

```bash
pip install pytest
```

## Running the Tests

**Execute all test cases:**

```bash
pytest -v
```

**Step 1:**

```bash
pytest test_problem.py test_solution_preview.py -v
```

**Step 2:**

```bash
pytest test_mock_basics.py test_payment.py test_return_values.py test_return_value_example.py -v
```

**Step 3:**

```bash
pytest test_notifications.py test_date_utils.py test_weather_patch.py test_patch_method.py test_patch_method_2.py -v
```

**Step 4:**

```bash
pytest test_verify_calls.py test_verify_payment.py -v
```

**Step 5:**

```bash
pytest test_mock_exceptions.py test_retry.py test_mock_time.py test_side_effect_func.py -v
```

## Test Results

All test cases were executed successfully.

| Result | Count |
|---|---:|
| Passed | 25 |
| Failed | 0 |
| Skipped | 0 |
| XFailed | 0 |
| **Total** | **25** |

## Conclusion

Lab 06 was completed successfully, covering mocking and test doubles with Python and pytest. The exercises provided practical experience in creating mock objects, replacing external dependencies, checking function calls, and handling exceptions and retry operations. These techniques make unit tests more predictable, efficient, and reliable.
