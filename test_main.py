import unittest
from unittest.mock import patch, MagicMock
from main import Calculator, CalculatorUI  # Import actual classes from main.py

class TestCalculator(unittest.TestCase):

    def setUp(self):
        self.calculator = Calculator()

    def test_add_positive_floats(self):
        result = self.calculator.add(2.5, 3.7)
        self.assertAlmostEqual(result, 6.2, places=6)
        self.assertAlmostEqual(self.calculator.getResult(), 6.2, places=6)

    def test_add_positive_and_negative_floats(self):
        result = self.calculator.add(5.0, -2.5)
        self.assertAlmostEqual(result, 2.5, places=6)
        self.assertAlmostEqual(self.calculator.getResult(), 2.5, places=6)

    def test_subtract_positive_floats(self):
        result = self.calculator.subtract(10.5, 5.2)
        self.assertAlmostEqual(result, 5.3, places=6)
        self.assertAlmostEqual(self.calculator.getResult(), 5.3, places=6)

    def test_subtract_negative_floats(self):
        result = self.calculator.subtract(-10.5, -5.2)
        self.assertAlmostEqual(result, -5.3, places=6)
        self.assertAlmostEqual(self.calculator.getResult(), -5.3, places=6)

    def test_multiply_positive_floats(self):
        result = self.calculator.multiply(3.14, 2.0)
        self.assertAlmostEqual(result, 6.28, places=6)
        self.assertAlmostEqual(self.calculator.getResult(), 6.28, places=6)

    def test_multiply_positive_and_negative_floats(self):
        result = self.calculator.multiply(3.14, -2.0)
        self.assertAlmostEqual(result, -6.28, places=6)
        self.assertAlmostEqual(self.calculator.getResult(), -6.28, places=6)

    def test_divide_positive_floats(self):
        result = self.calculator.divide(10.0, 2.0)
        self.assertAlmostEqual(result, 5.0, places=6)
        self.assertAlmostEqual(self.calculator.getResult(), 5.0, places=6)

    def test_divide_negative_floats(self):
        result = self.calculator.divide(-10.0, -2.0)
        self.assertAlmostEqual(result, 5.0, places=6)
        self.assertAlmostEqual(self.calculator.getResult(), 5.0, places=6)

    def test_divide_by_zero(self):
        with self.assertRaises(ValueError) as context:
            self.calculator.divide(10.0, 0.0)
        self.assertEqual(str(context.exception), "Cannot divide by zero")

    def test_get_result(self):
        self.assertEqual(self.calculator.getResult(), 0.0)
        self.calculator.add(5.0, 3.0)
        self.assertEqual(self.calculator.getResult(), 8.0)

    def test_clear(self):
        self.calculator.add(5.0, 3.0)
        self.calculator.clear()
        self.assertEqual(self.calculator.getResult(), 0.0)

    def test_large_float_division(self):
        dividend = 1.7976931348623157E+308
        divisor = 1.0
        result = self.calculator.divide(dividend, divisor)
        self.assertAlmostEqual(result, dividend, places=6)

    def test_addition_with_large_numbers(self):
        num1 = 1.7976931348623157E+308
        num2 = 1.7976931348623157E+308
        result = self.calculator.add(num1, num2)
        self.assertAlmostEqual(result, 3.5953862697246314E+308, places=6)

    def test_division_precision(self):
        result = self.calculator.divide(10.0, 3.0)
        self.assertAlmostEqual(result, 3.3333333333333335, places=6)

    def test_overflow_handling(self):
        num1 = 1.7976931348623157E+308
        num2 = 2.0
        result = self.calculator.multiply(num1, num2)
        self.assertEqual(self.calculator.result, float('inf'))

class TestCalculatorUI(unittest.TestCase):

    def setUp(self):
        self.calculator = Calculator()
        self.ui = CalculatorUI(self.calculator)

    @patch('builtins.input', side_effect=['0'])
    @patch('builtins.print')
    def test_start_exits_on_zero(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_called_with("Exiting calculator. Goodbye!")

    @patch('builtins.input', side_effect=['5', '0'])
    @patch('builtins.print')
    def test_invalid_choice(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_called_with("Invalid choice. Please try again.")

    @patch('builtins.input', side_effect=['1', '2.5', '3.7', '0'])
    @patch('builtins.print')
    def test_add_operation(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_called_with("2.5 + 3.7 = 6.2")

    @patch('builtins.input', side_effect=['2', '10.5', '5.2', '0'])
    @patch('builtins.print')
    def test_subtract_operation(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_called_with("10.5 - 5.2 = 5.3")

    @patch('builtins.input', side_effect=['3', '3.14', '2.0', '0'])
    @patch('builtins.print')
    def test_multiply_operation(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_called_with("3.14 * 2.0 = 6.28")

    @patch('builtins.input', side_effect=['4', '10.0', '2.0', '0'])
    @patch('builtins.print')
    def test_divide_operation(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_called_with("10.0 / 2.0 = 5.0")

    @patch('builtins.input', side_effect=['4', '10.0', '0', '0'])
    @patch('builtins.print')
    def test_divide_by_zero_ui(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_called_with("Error: Cannot divide by zero")

    @patch('builtins.input', side_effect=['5', '0'])
    @patch('builtins.print')
    def test_clear_operation(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_called_with("Calculator cleared. Result reset to 0.0")

    @patch('builtins.input', side_effect=['1', 'abc', '2.0', '0'])
    @patch('builtins.print')
    def test_invalid_input_number(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_called_with("Invalid input. Please enter a number.")

    @patch('builtins.input', side_effect=['1', '2.5', '3.7', '5', '0'])
    @patch('builtins.print')
    def test_operations_chaining(self, mock_print, mock_input):
        self.ui.start()
        calls = [call("Welcome to the Calculator!"), call("\n--- Calculator Menu ---"), call("1. Add"), call("2. Subtract"), call("3. Multiply"), call("4. Divide"), call("5. Clear Result"), call("0. Exit"), call("-----------------------"), call("Enter your choice: "), call("Enter first number: "), call("Enter second number: "), call("2.5 + 3.7 = 6.2"), call("Current result: 6.2"), call("\n--- Calculator Menu ---"), call("1. Add"), call("2. Subtract"), call("3. Multiply"), call("4. Divide"), call("5. Clear Result"), call("0. Exit"), call("-----------------------"), call("Enter your choice: "), call("Calculator cleared. Result reset to 0.0"), call("Current result: 0.0"), call("\n--- Calculator Menu ---"), call("1. Add"), call("2. Subtract"), call("3. Multiply"), call("4. Divide"), call("5. Clear Result"), call("0. Exit"), call("-----------------------"), call("Enter your choice: "), call("Exiting calculator. Goodbye!")]
        mock_print.assert_has_calls(calls)
from unittest.mock import call

if __name__ == '__main__':
    unittest.main()