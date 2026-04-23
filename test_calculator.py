"""
Модульные тесты для модуля calculator.
"""
import pytest
from calculator import add, subtract, multiply, divide


class TestAdd:
    """Тесты для функции сложения."""

    def test_add_positive_numbers(self):
        assert add(2, 3) == 5

    def test_add_negative_numbers(self):
        assert add(-1, -1) == -2

    def test_add_mixed_numbers(self):
        assert add(-1, 5) == 4

    def test_add_zeros(self):
        assert add(0, 0) == 0


class TestSubtract:
    """Тесты для функции вычитания."""

    def test_subtract_positive_numbers(self):
        assert subtract(5, 3) == 2

    def test_subtract_negative_result(self):
        assert subtract(3, 5) == -2

    def test_subtract_zeros(self):
        assert subtract(0, 0) == 0


class TestMultiply:
    """Тесты для функции умножения."""

    def test_multiply_positive_numbers(self):
        assert multiply(3, 4) == 12

    def test_multiply_by_zero(self):
        assert multiply(5, 0) == 0

    def test_multiply_negative_numbers(self):
        assert multiply(-2, -3) == 6


class TestDivide:
    """Тесты для функции деления."""

    def test_divide_positive_numbers(self):
        assert divide(10, 2) == 5

    def test_divide_with_remainder(self):
        assert divide(7, 2) == 3.5

    def test_divide_by_zero_raises_error(self):
        with pytest.raises(ValueError, match="Деление на ноль невозможно!"):
            divide(5, 0)

    def test_divide_zero_by_number(self):
        assert divide(0, 5) == 0
