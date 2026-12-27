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

def calcular(a, operacao, b):
    if operacao == "+":
        return somar(a, b)
    elif operacao == "-":
        return subtrair(a, b)
    elif operacao == "*":
        return multiplicar(a, b)
    elif operacao == "/":
        return dividir(a, b)
    raise ValueError(f"Operação inválida: {operacao}")

def ler_numero(pergunta):
    while True:
        try:
            return float(input(pergunta))
        except ValueError:
            print("Erro: escreve um número, por exemplo 10 ou 2.5.")

def main():
    print("Calculadora simples")
    print("Operações: + - * /")
    a = ler_numero("Primeiro número: ")
    operacao = input("Operação (+, -, *, /): ")
    b = ler_numero("Segundo número: ")
    try:
        resultado = calcular(a, operacao, b)
    except (ZeroDivisionError, ValueError) as erro:
        print(f"Erro: {erro}")
    else:
        print("Resultado:", resultado)

if __name__ == "__main__":
    main()
