import unittest
from unittest.mock import patch, MagicMock
from io import StringIO
from main import Calculator, CalculatorUI

class TestCalculator(unittest.TestCase):

    def setUp(self):
        self.calculator = Calculator()

    def test_add_positive_floats(self):
        result = self.calculator.add(10.5, 20.3)
        self.assertEqual(result, 30.8)
        self.assertEqual(self.calculator.getResult(), 30.8)

    def test_add_mixed_floats_and_zero(self):
        result = self.calculator.add(-5.7, 5.7)
        self.assertEqual(result, 0.0)
        self.assertEqual(self.calculator.getResult(), 0.0)

    def test_subtract_standard_floats(self):
        result = self.calculator.subtract(10.5, 3.2)
        self.assertEqual(result, 7.3)
        self.assertEqual(self.calculator.getResult(), 7.3)

    def test_subtract_negative_numbers_and_zero(self):
        result = self.calculator.subtract(2.5, -5.0)
        self.assertEqual(result, 7.5)
        self.assertEqual(self.calculator.getResult(), 7.5)

    def test_multiply_standard_positive_floats(self):
        result = self.calculator.multiply(10.5, 2.0)
        self.assertEqual(result, 21.0)
        self.assertEqual(self.calculator.getResult(), 21.0)

    def test_multiply_negative_and_zero_floats(self):
        result = self.calculator.multiply(-5.0, 0.0)
        self.assertEqual(result, 0.0)
        self.assertEqual(self.calculator.getResult(), 0.0)

    def test_divide_positive_floats(self):
        result = self.calculator.divide(10.0, 2.0)
        self.assertEqual(result, 5.0)
        self.assertEqual(self.calculator.getResult(), 5.0)

    def test_divide_negative_and_decimal_floats(self):
        result = self.calculator.divide(-7.5, 2.5)
        self.assertEqual(result, -3.0)
        self.assertEqual(self.calculator.getResult(), -3.0)

    def test_divide_by_zero_raises_value_error(self):
        with self.assertRaises(ValueError) as context:
            self.calculator.divide(5.0, 0.0)
        self.assertEqual(str(context.exception), "Error: Division by zero is not allowed.")

    def test_get_result(self):
        self.calculator.add(5.0, 3.0)
        self.assertEqual(self.calculator.getResult(), 8.0)

    def test_clear_result(self):
        self.calculator.add(5.0, 3.0)
        self.calculator.clear()
        self.assertEqual(self.calculator.getResult(), 0.0)

class TestCalculatorUI(unittest.TestCase):

    def setUp(self):
        self.calculator = Calculator()
        self.ui = CalculatorUI(self.calculator)
        self.mock_stdout = StringIO()

    def tearDown(self):
        self.mock_stdout.close()

    @patch('builtins.input', side_effect=['1', '10', '5', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_add_operation_from_ui(self, stdout_mock, input_mock):
        self.ui.start()
        self.assertIn("Result: 10.0 + 5.0 = 15.00", stdout_mock.getvalue())

    @patch('builtins.input', side_effect=['2', '10', '5', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_subtract_operation_from_ui(self, stdout_mock, input_mock):
        self.ui.start()
        self.assertIn("Result: 10.0 - 5.0 = 5.00", stdout_mock.getvalue())

    @patch('builtins.input', side_effect=['3', '10', '5', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_multiply_operation_from_ui(self, stdout_mock, input_mock):
        self.ui.start()
        self.assertIn("Result: 10.0 * 5.0 = 50.00", stdout_mock.getvalue())

    @patch('builtins.input', side_effect=['4', '10', '5', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_divide_operation_from_ui(self, stdout_mock, input_mock):
        self.ui.start()
        self.assertIn("Result: 10.0 / 5.0 = 2.00", stdout_mock.getvalue())

    @patch('builtins.input', side_effect=['5', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_clear_operation_from_ui(self, stdout_mock, input_mock):
        self.ui.start()
        self.assertIn("Calculator cleared. Result reset to 0.0", stdout_mock.getvalue())

    @patch('builtins.input', side_effect=['4', '10', '0', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_divide_by_zero_error_from_ui(self, stdout_mock, input_mock):
        self.ui.start()
        self.assertIn("Calculation Error: Error: Division by zero is not allowed.", stdout_mock.getvalue())

    @patch('builtins.input', side_effect=['1', 'abc', '5', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_invalid_input_for_number_from_ui(self, stdout_mock, input_mock):
         self.ui.start()
         self.assertIn("Invalid input. Please enter a valid floating-point number.", stdout_mock.getvalue())

    @patch('builtins.input', side_effect=['7', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_invalid_menu_choice_from_ui(self, stdout_mock, input_mock):
        self.ui.start()
        self.assertIn("Invalid choice. Please enter a number between 1 and 6.", stdout_mock.getvalue())

    @patch('builtins.input', side_effect=['6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_exit_application_from_ui(self, stdout_mock, mock_input):
        self.ui.start()
        self.assertIn("Exiting application. Goodbye!", stdout_mock.getvalue())