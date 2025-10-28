# Rule-Based Python Project

Pure rule-based Python project with comprehensive testing.

## Description
Rule-based testing: [
  {
    "functional_requirements": [
      "The system shall perform addition of two floating-point numbers, return and store the sum (FR-001).",
      "The system shall perform subtraction of two floating-point numbers, return and store the difference (FR-002).",
      "The system shall perform multiplication of two floating-point numbers, return and store the product (FR-003).",
      "The system shall perform division of two floating-point numbers, return and store the quotient, raising ValueError when the divisor (b) is 0 (FR-004).",
      "The system shall maintain the current calculation result by storing the result of the last performed operation and providing a method to retrieve it (FR-005).",
      "The system shall provide functionality to reset the calculator state by setting the stored result to 0.0 upon user selection of the clear option (FR-006).",
      "The system shall display a menu with available operations (Addition, Subtraction, Multiplication, Division, Clear, Exit) and the current result (FR-007).",
      "The system shall handle user menu selection (accepting choices 1-6) and floating-point number input, validating input format and handling invalid entries (FR-008).",
      "The system shall execute selected operations, get two numbers from the user, perform the operation, and display the result in the format \"num1 operator num2 = result\" (FR-009).",
      "The system shall manage application startup (displaying welcome message, entering main loop), continuously display the menu until exit is selected, and handle graceful termination with a goodbye message (FR-010)."
    ],
    "non_functional_requirements": [
      "Operations shall complete within 1 second.",
      "The application shall not exceed 50MB of RAM.",
      "The application shall start within 3 seconds.",
      "The system shall handle all input errors gracefully without crashing.",
      "Arithmetic operations shall maintain floating-point precision.",
      "The system shall continue operation after handling errors.",
      "Menu options shall be clearly labeled and numbered.",
      "The system shall provide immediate feedback for all user actions.",
      "Error messages shall be clear and informative.",
      "Users shall be able to return to the main menu after each operation.",
      "The application shall follow object-oriented design principles.",
      "Business logic shall be separated from the user interface.",
      "Code shall include appropriate comments and documentation."
    ],
    "constraints": [
      "The application is limited to basic arithmetic operations (addition, subtraction, multiplication, division).",
      "There is no support for complex mathematical functions.",
      "It is a single-user application (no concurrent usage).",
      "There is no data persistence between application sessions.",
      "The application is limited to floating-point number precision.",
      "The application must run on cross-platform (Windows, macOS, Linux).",
      "The application requires a Python 3.x environment.",
      "The interface must be a command-line terminal/console."
    ],
    "uml_entities": [
      {
        "name": "Calculator",
        "attributes": [
          "result: float"
        ],
        "methods": [
          "__init__()",
          "add(a: float, b: float): float",
          "subtract(a: float, b: float): float",
          "multiply(a: float, b: float): float",
          "divide(a: float, b: float): float",
          "getResult(): float",
          "clear(): void"
        ]
      },
      {
        "name": "CalculatorUI",
        "attributes": [
          "calculator: Calculator"
        ],
        "methods": [
          "__init__()",
          "start(): void",
          "showMenu(): void",
          "getNumberInput(prompt: str): float",
          "performCalculation(choice: str): void"
        ]
      }
    ],
    "relationships": [
      {
        "from": "CalculatorUI",
        "to": "Calculator",
        "type": "association",
        "label": "uses"
      }
    ],
    "sequence_diagram": {
      "participants": [
        {
          "name": "User",
          "type": "actor"
        },
        {
          "name": "CalculatorUI",
          "type": "boundary"
        },
        {
          "name": "Calculator",
          "type": "control"
        }
      ],
      "messages": [
        {
          "order": 1,
          "from": "User",
          "to": "CalculatorUI",
          "message": "start_application()"
        },
        {
          "order": 2,
          "from": "CalculatorUI",
          "to": "User",
          "message": "display_welcome_message()"
        },
        {
          "order": 3,
          "from": "CalculatorUI",
          "to": "User",
          "message": "showMenu() (with current result)"
        },
        {
          "order": 4,
          "from": "User",
          "to": "CalculatorUI",
          "message": "select_menu_option(\"1\") (Addition)"
        },
        {
          "order": 5,
          "from": "CalculatorUI",
          "to": "User",
          "message": "prompt_for_first_number()"
        },
        {
          "order": 6,
          "from": "User",
          "to": "CalculatorUI",
          "message": "enter_number(\"10.5\")"
        },
        {
          "order": 7,
          "from": "CalculatorUI",
          "to": "User",
          "message": "prompt_for_second_number()"
        },
        {
          "order": 8,
          "from": "User",
          "to": "CalculatorUI",
          "message": "enter_number(\"5.2\")"
        },
        {
          "order": 9,
          "from": "CalculatorUI",
          "to": "Calculator",
          "message": "add(10.5, 5.2)"
        },
        {
          "order": 10,
          "from": "Calculator",
          "to": "Calculator",
          "message": "calculate_sum(10.5, 5.2)"
        },
        {
          "order": 11,
          "from": "Calculator",
          "to": "CalculatorUI",
          "message": "return_sum(15.7)"
        },
        {
          "order": 12,
          "from": "CalculatorUI",
          "to": "Calculator",
          "message": "set_result(15.7) (to store current result)"
        },
        {
          "order": 13,
          "from": "CalculatorUI",
          "to": "User",
          "message": "display_calculation_result(\"10.5 + 5.2 = 15.7\")"
        },
        {
          "order": 14,
          "from": "CalculatorUI",
          "to": "User",
          "message": "showMenu() (with updated result)"
        }
      ]
    },
    "use_case_diagram": {
      "actors": [
        {
          "name": "End User",
          "alias": "A_EndUser"
        }
      ],
      "system_boundary": {
        "name": "Calculator Application",
        "use_cases": [
          {
            "name": "Perform Addition",
            "alias": "UC_Add"
          },
          {
            "name": "Perform Subtraction",
            "alias": "UC_Subtract"
          },
          {
            "name": "Perform Multiplication",
            "alias": "UC_Multiply"
          },
          {
            "name": "Perform Division",
            "alias": "UC_Divide"
          },
          {
            "name": "Clear Result",
            "alias": "UC_Clear"
          },
          {
            "name": "Exit Application",
            "alias": "UC_Exit"
          }
        ]
      },
      "associations": [
        {
          "from": "A_EndUser",
          "to": "UC_Add"
        },
        {
          "from": "A_EndUser",
          "to": "UC_Subtract"
        },
        {
          "from": "A_EndUser",
          "to": "UC_Multiply"
        },
        {
          "from": "A_EndUser",
          "to": "UC_Divide"
        },
        {
          "from": "A_EndUser",
          "to": "UC_Clear"
        },
        {
          "from": "A_EndUser",
          "to": "UC_Exit"
        }
      ]
    }
  }
]

## Files
- `main.py`: Main rule-based Python code (your original code)
- `test_main.py`: Unit tests for the rule-based code
- `.github/workflows/python-tests.yml`: GitHub Actions workflow for testing

## Project Structure
This repository contains:
1. Your original rule-based code in `main.py`
2. Unit tests specifically designed to test your rule-based code
3. Automated testing via GitHub Actions

## Running Tests Locally

```bash
# Run unit tests
python -m unittest test_main.py -v

# Run with coverage (if coverage installed)
python -m coverage run -m unittest test_main.py
python -m coverage report
```

## Test Status

![Python Tests](https://github.com/yenulisiri/rule-based-test-4e0be000/actions/workflows/python-tests.yml/badge.svg)

View test results: https://github.com/yenulisiri/rule-based-test-4e0be000/actions

## What This Tests
This project tests your rule-based code against the specified test cases to validate:
- Correctness of business logic
- Proper error handling
- Expected functionality
- Edge cases and boundary conditions
