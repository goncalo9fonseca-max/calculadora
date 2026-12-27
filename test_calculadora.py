import pytest
from calculadora import (
    somar, subtrair, multiplicar, dividir,
    calcular, potencia, raiz_quadrada, registar,
)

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

def test_potencia():
    assert potencia(2, 3) == 8

def test_raiz_quadrada():
    assert raiz_quadrada(9) == 3

def test_raiz_de_negativo():
    with pytest.raises(ValueError):
        raiz_quadrada(-4)

def test_potencia_fracionaria_de_negativo():
    with pytest.raises(ValueError):
        potencia(-8, 0.5)

def test_calcular_potencia():
    assert calcular(2, "^", 3) == 8

def test_calcular_raiz():
    assert calcular(16, "r") == 4

def test_registar_conta():
    historico = []
    registar(historico, 5, "+", 3, 8.0)
    assert historico == ["5 + 3 = 8.0"]

def test_registar_raiz():
    historico = []
    registar(historico, 9, "r", None, 3.0)
    assert historico == ["√9 = 3.0"]
