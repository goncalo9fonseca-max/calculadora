import json
import math
import os

FICHEIRO = "historico.json"
OPERACOES = ["+", "-", "*", "/", "^", "r"]

def somar(a, b):
    return a + b

def subtrair(a, b):
    return a - b

def multiplicar(a, b):
    return a * b

def dividir(a, b):
    if b == 0:
        raise ZeroDivisionError("Não se pode dividir por zero.")
    return a / b

def potencia(a, b):
    if a < 0 and b != int(b):
        raise ValueError("Não se calculam potências fracionárias de números negativos.")
    return a ** b

def raiz_quadrada(a):
    if a < 0:
        raise ValueError("Não se pode tirar raiz quadrada de um número negativo.")
    return math.sqrt(a)

def calcular(a, operacao, b=None):
    if operacao == "+":
        return somar(a, b)
    elif operacao == "-":
        return subtrair(a, b)
    elif operacao == "*":
        return multiplicar(a, b)
    elif operacao == "/":
        return dividir(a, b)
    elif operacao == "^":
        return potencia(a, b)
    elif operacao == "r":
        return raiz_quadrada(a)
    raise ValueError(f"Operação inválida: {operacao}")

def registar(historico, a, operacao, b, resultado):
    if operacao == "r":
        texto = f"√{a} = {resultado}"
    else:
        texto = f"{a} {operacao} {b} = {resultado}"
    historico.append(texto)
    return texto

def carregar_historico(ficheiro=FICHEIRO):
    if os.path.exists(ficheiro):
        with open(ficheiro, "r", encoding="utf-8") as f:
            return json.load(f)
    return []

def guardar_historico(historico, ficheiro=FICHEIRO):
    with open(ficheiro, "w", encoding="utf-8") as f:
        json.dump(historico, f, ensure_ascii=False, indent=2)

def ler_numero(pergunta):
    while True:
        try:
            return float(input(pergunta))
        except ValueError:
            print("Erro: escreve um número, por exemplo 10 ou 2.5.")

def ler_operacao():
    while True:
        operacao = input("Operação (+, -, *, /, ^, r para raiz quadrada): ").strip()
        if operacao in OPERACOES:
            return operacao
        print("Erro: escolhe uma das operações indicadas.")

def fazer_conta(historico):
    a = ler_numero("Primeiro número: ")
    operacao = ler_operacao()
    b = None if operacao == "r" else ler_numero("Segundo número: ")
    try:
        resultado = calcular(a, operacao, b)
    except (ZeroDivisionError, ValueError) as erro:
        print(f"Erro: {erro}")
        return
    registar(historico, a, operacao, b, resultado)
    guardar_historico(historico)
    print("Resultado:", resultado)

def main():
    historico = carregar_historico()
    while True:
        print("\n1 - Fazer uma conta")
        print("2 - Ver histórico")
        print("3 - Sair")
        opcao = input("Escolhe uma opção: ").strip()

        if opcao == "1":
            fazer_conta(historico)
        elif opcao == "2":
            if not historico:
                print("Ainda não há contas.")
            for i, linha in enumerate(historico, start=1):
                print(f"{i}. {linha}")
        elif opcao == "3":
            print("Até já!")
            break
        else:
            print("Opção inválida.")

if __name__ == "__main__":
    main()
