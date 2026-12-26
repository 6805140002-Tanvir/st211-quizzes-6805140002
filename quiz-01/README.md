# Quiz 01 – Roman Numeral Converter

## 1. Overview

This quiz focuses on developing a Roman numeral conversion program in Python and checking its correctness with pytest. The implementation is tested using different input patterns, including valid and invalid Roman numeral cases.

## 2. Testing Scope

The test cases cover the following situations:

- Individual Roman numeral characters.
- Combinations of multiple symbols.
- Subtraction rules in Roman numerals.
- Different combinations of uppercase and lowercase letters.
- Invalid Roman numeral inputs.

## 3. Project Files

| File | Purpose |
|---|---|
| `README.md` | Provides project information and instructions. |
| `solution.py` | Contains the Roman numeral conversion implementation. |
| `test_solution.py` | Includes test cases for checking the converter. |

## 4. Running the Tests

Execute the following command in the terminal:

```bash
pytest test_solution.py -v
```

This command runs the test file and displays the result of each test case.

## 5. Execution Results

The test execution produced the following output:

```text
test_solution.py::test_single_symbol PASSED
test_solution.py::test_multiple_symbols PASSED
test_solution.py::test_subtractive_notation PASSED
test_solution.py::test_mixed_case PASSED
test_solution.py::test_invalid_roman PASSED

============================== 5 passed in 0.00s ==============================
```

### Result Summary

| Test Status | Count |
|---|---:|
| Passed | 5 |
| Failed | 0 |
| Total | 5 |

**Final result:** All five test cases passed successfully.

## 6. Conclusion

The quiz was completed successfully, with all test cases passing. The testing process confirmed that the Roman numeral converter handles individual symbols, combined values, subtraction rules, mixed cases, and invalid inputs as expected.</Writing
