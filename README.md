# ST211– Automated Software Testing Quiz Repository

## Introduction

This repository contains practical lab exercises and quizzes completed as part of the **192-211 Automated Software Testing** course. It includes Python programming tasks and examples of automated testing using pytest.

The folders are arranged by lab and quiz numbers, making it easier to access and review each exercise.

## Author Information

- **Name:** Tanvir Ali
- **Student ID:** 6805140002

## Repository Organization

The project is divided into the following sections:

```text
st211-quizzes-6805140002/
│
├── Lab-01/       # Introduction to Testing
├── Lab-02/       # Test Structure and Assertions
├── Lab-03/       # Pytest Tools and Features
├── Lab-04/       # Fixtures and Test Preparation
├── Lab-05/       # Parameterized Testing
├── Lab-06/       # Mocking and Test Doubles
├── Lab-07/       # Coverage and Code Quality
│
├── quiz-01/      # Roman Numeral Converter Testing
│
├── .gitignore
└── README.md
```

Each folder includes the relevant Python programs and test scripts. Individual README files provide details about the exercises and how to execute them.

## Tools and Technologies

The following tools were used throughout the coursework:

- **Python:** Used to write the programs and exercise solutions.
- **pytest:** Handles the automated test execution.
- **pytest-cov:** Measures code coverage.
- **Git and GitHub:** Used for source control and managing project files.

## Development Setup

The project was created and tested with the following configuration:

| Component | Version / Tool |
|---|---|
| Operating System | macOS |
| Programming Language | Python 3.13.3 |
| Testing Framework | pytest |
| Coverage Plugin | pytest-cov (Lab-07) |
| Code Editor | Visual Studio Code |

## Executing Tests

To run the exercises, first open the repository in the terminal and move into the folder you want to test.

**Example: Running Lab-01**

```bash
cd Lab-01
python -m pytest -v
```

**Running a particular test file**

```bash
python -m pytest test_calculator.py -v
```

**Running Quiz-01**

```bash
cd quiz-01
python -m pytest -v
```

The `-v` option displays detailed information about each test case.

**Important:** Some exercises may include intentionally failing tests or demonstrate specific pytest configurations. Check the README inside the relevant folder before running them.

## Topics Practiced

The repository covers several important areas of automated software testing:

- Basic testing concepts and assertion methods.
- Test organization and independent test execution.
- Pytest markers, skipped tests, and strictness settings.
- Fixtures, setup, teardown, and fixture scopes.
- Parameterized and data-driven test approaches.
- Mock objects, patching, and test doubles.
- Code coverage and branch coverage.
- Creating and executing automated test cases.

## Conclusion

This repository serves as a collection of practical exercises completed during the Automated Software Testing course. Through these labs and quizzes, I gained experience writing Python tests, working with pytest, managing dependencies, and evaluating software quality through different testing techniques.
