import pytest
from calculadora import somar, subtrair, multiplicar, dividir, calcular

def test_somar():
    assert somar(5, 8) == 13

def test_subtrair():
    assert subtrair(10, 4) == 6

def test_multiplicar():
    assert multiplicar(3, 4) == 12

def test_dividir():
    assert dividir(9, 3) == 3

def test_dividir_por_zero():
    with pytest.raises(ZeroDivisionError):
        dividir(5, 0)

def test_operacao_invalida():
    with pytest.raises(ValueError):
        calcular(1, "%", 2)

