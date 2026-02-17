"""
Модульные тесты для класса Calculator с использованием pytest.
Лабораторная работа 6.
"""

import pytest
from calculator import Calculator

@pytest.fixture
def calc():
    """Фикстура, возвращающая новый экземпляр Calculator для каждого теста"""
    return Calculator()



def test_add_basic(calc):
    """Базовый тест сложения"""
    result = calc.add(2, 3)
    assert result == 5

def test_subtract_basic(calc):
    """Базовый тест вычитания"""
    result = calc.subtract(10, 4)
    assert result == 6


@pytest.mark.parametrize("a,b,expected", [
    (1, 2, 3),
    (-1, -2, -3),
    (0, 5, 5),
    (2.5, 2.5, 5.0),
    (-3, 3, 0)
])
def test_add_parameterized(calc, a, b, expected):
    """Параметризованный тест сложения с разными данными"""
    result = calc.add(a, b)
    assert result == expected


@pytest.mark.parametrize("a,b,expected", [
    (3, 4, 12),
    (-3, 4, -12),
    (0, 100, 0),
    (2.5, 4, 10.0)
])
def test_multiply_parameterized(calc, a, b, expected):
    """Параметризованный тест умножения"""
    result = calc.multiply(a, b)
    assert result == expected



def test_divide_by_zero_raises_exception(calc):
    """Тест что деление на ноль вызывает исключение"""
    with pytest.raises(ValueError) as exc_info:
        calc.divide(5, 0)
    
    assert str(exc_info.value) == "Cannot divide by zero!"

def test_is_prime_negative_raises_exception(calc):
    """Тест что проверка простоты отрицательного числа вызывает исключение"""
    with pytest.raises(ValueError) as exc_info:
        calc.is_prime(-5)
    
    assert str(exc_info.value) == "Number must be positive!"


@pytest.mark.parametrize("number,expected", [
    (2, True),
    (3, True),
    (5, True),
    (7, True),
    (11, True),
    (13, True),
    (17, True),
    (19, True),
])
def test_is_prime_true_numbers(calc, number, expected):
    """Тест что простые числа правильно определяются"""
    result = calc.is_prime(number)
    assert result == expected


@pytest.mark.parametrize("number,expected", [
    (1, False),
    (4, False),
    (6, False),
    (8, False),
    (9, False),
    (10, False),
    (12, False),
    (15, False),
])
def test_is_prime_false_numbers(calc, number, expected):
    """Тест что составные числа правильно определяются"""
    result = calc.is_prime(number)
    assert result == expected


@pytest.mark.parametrize("n,expected", [
    (0, 1),
    (1, 1),
    (2, 2),
    (3, 6),
    (4, 24),
    (5, 120),
    (6, 720),
])
def test_factorial_positive(calc, n, expected):
    """Тест факториала для положительных чисел"""
    result = calc.factorial(n)
    assert result == expected

def test_factorial_negative_raises_exception(calc):
    """Тест что факториал отрицательного числа вызывает исключение"""
    with pytest.raises(ValueError) as exc_info:
        calc.factorial(-1)
    
    assert str(exc_info.value) == "Factorial is not defined for negative numbers!"



@pytest.mark.parametrize("base,exponent,expected", [
    (2, 3, 8),
    (5, 0, 1),
    (2, -2, 0.25),
    (0.5, 2, 0.25),
    (10, 1, 10),
])
def test_power_parameterized(calc, base, exponent, expected):
    """Параметризованный тест возведения в степень"""
    result = calc.power(base, exponent)
    assert result == expected



def test_factorial_large_number(calc):
    """Тест для большого факториала"""
    result = calc.factorial(10)
    assert result == 3628800

def test_add_returns_correct_type(calc):
    """Тест что сложение возвращает правильный тип данных"""
    result_int = calc.add(2, 3)
    result_float = calc.add(2.5, 3.5)
    assert isinstance(result_int, (int, float))
    assert isinstance(result_float, float)


if __name__ == "__main__":
    print("Для запуска тестов используйте команду: pytest test_calculator_pytest.py -v")
    print("\nИли запустите быстрые тесты: pytest test_calculator_pytest.py -v -m 'not slow'")