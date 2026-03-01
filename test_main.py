import pytest
from io import StringIO
from unittest.mock import patch

from main import add, subtract, multiply, divide


class TestAdd:
    def test_add_two_positive_integers(self):
        assert add(2, 5) == 7

    def test_add_positive_and_negative(self):
        assert add(10, -3) == 7

    def test_add_two_negative_numbers(self):
        assert add(-10, -4) == -14

    def test_add_decimals(self):
        assert add(3.1, 5.8) == pytest.approx(8.9)

    def test_add_zero(self):
        assert add(12, 0) == 12


class TestSubtract:
    def test_subtract_smaller_from_larger(self):
        assert subtract(3, 2) == 1

    def test_subtract_larger_from_smaller(self):
        assert subtract(2, 3) == -1

    def test_subtract_negative_from_positive(self):
        assert subtract(14, -3) == 17

    def test_subtract_decimals(self):
        assert subtract(9.2, 1.2) == pytest.approx(8.0)


class TestMultiply:
    def test_multiply_two_positive_integers(self):
        assert multiply(10, 10) == 100

    def test_multiply_by_zero(self):
        assert multiply(1, 0) == 0

    def test_multiply_two_negative_numbers(self):
        assert multiply(-3, -90) == 270

    def test_multiply_positive_and_negative(self):
        assert multiply(2, -5) == -10

    def test_multiply_decimals(self):
        assert multiply(2.5, 4.0) == pytest.approx(10.0)


class TestDivide:
    def test_divide_even_result(self):
        assert divide(10, 2) == pytest.approx(5.0)

    def test_divide_decimal_result(self):
        assert divide(10, 4) == pytest.approx(2.5)

    def test_divide_negative_result(self):
        assert divide(-9, 3) == pytest.approx(-3.0)

    def test_divide_by_negative_divisor(self):
        assert divide(9, -3) == pytest.approx(-3.0)

    def test_divide_fraction_less_than_one(self):
        assert divide(2, 3) == pytest.approx(0.666666, rel=1e-5)


class TestEdgeCases:
    def test_divide_by_zero(self):
        with pytest.raises(ZeroDivisionError):
            divide(15, 0)

    def test_divide_zero_by_zero(self):
        with pytest.raises(ZeroDivisionError):
            divide(0, 0)

    def test_operations_with_large_numbers(self):
        large_num = 10 ** 10
        assert add(large_num, large_num) == 2 * 10 ** 10
        assert multiply(large_num, 2) == 2 * 10 ** 10

    def test_subtract_same_value(self):
        assert subtract(5, 5) == pytest.approx(0.0)

    def test_multiply_by_one(self):
        assert multiply(100000, 1) == 100000


def run_calculator(user_inputs):
    input_iter = iter(user_inputs)
    captured = StringIO()

    with patch("builtins.input", side_effect=input_iter), patch("sys.stdout", captured):
        import runpy
        runpy.run_module("main", run_name="__main__", alter_sys=False)

    return captured.getvalue()


class TestIntegration:

    def test_addition_is_correct(self):
        output = run_calculator(['+', '3', 'Q'])
        assert '0 + 3.0 = 3.0' in output
        assert 'Result: 3.0' in output

    def test_clear_resets_is_working(self):
        output = run_calculator(['+', '100', 'C', 'Q'])
        assert 'Calculator is cleared' in output
        assert 'Current result is: 0' in output

    def test_several_operations_give_the_right_result(self):
        output = run_calculator(['+', '5', '*', '3', '-', '2', 'Q'])
        assert '0 + 5.0 = 5.0'   in output
        assert '5.0 * 3.0 = 15.0' in output
        assert '15.0 - 2.0 = 13.0' in output

    def test_division_by_zero_shows_error_message(self):
        output = run_calculator(['+', '6', '/', '0', 'Q'])
        assert 'Error: Division by zero is not allowed' in output
        assert 'Exiting calculator' in output

    def test_invalid_operation_shows_error(self):
        output = run_calculator(['X', 'Q'])
        assert 'Invalid operation' in output
        assert 'Exiting calculator' in output

    def test_subtraction_from_zero_gives_negative_number(self):
        output = run_calculator(['-', '3', 'Q'])
        assert '0 - 3.0 = -3.0' in output

    def test_clear_then_new_calculation(self):
        output = run_calculator(['+', '1', 'C', '+', '5', 'Q'])
        assert '0 + 5.0 = 5.0' in output

    def test_decimal_input(self):
        output = run_calculator(['+', '1.5', '+', '2.5', 'Q'])
        assert '0 + 1.5 = 1.5'   in output
        assert '1.5 + 2.5 = 4.0' in output

    def test_quit_exits_immediately(self):
        output = run_calculator(['Q'])
        assert 'Exiting calculator' in output

    def test_full_session_addition_then_division(self):
        output = run_calculator(['+', '6', '/', '3', 'Q'])
        assert '0 + 6.0 = 6.0'  in output
        assert '6.0 / 3.0 = 2.0' in output
