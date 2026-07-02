import pytest
from calculate.calculator_program import calculate

def test_calculate_addition():
    assert calculate(1, 1, '+') == 2

def test_calculate_division():
    assert calculate(8, 2, '/') == 4

def test_calculate_subtraction():
    assert calculate(10, 4, '-') == 6

def test_calculate_subtraction_negative_result():
    assert calculate(4, 9, '-') == -5

def test_calculate_multiplication():
    assert calculate(6, 7, '*') == 42

def test_calculate_multiplication_by_zero():
    assert calculate(99, 0, '*') == 0

def test_calculate_float_numbers():
    assert calculate(2.5, 1.5, '+') == pytest.approx(4.0)

def test_calculate_unknown_operation():
    assert calculate(5, 5, 'unknown') == "Неизвестная операция."

'''
Задача. В настоящий момент реализовано три unit-теста
Проверяется корректность работы калькулятора для действий сложения, деления и неизвестной операции
Необходимо, как минимум, добавить тесты для следующих операций:
1. Вычитание
2. Умножение
Но будет круто, если ты сможешь придумать и добавить дополнительные тесты
'''
