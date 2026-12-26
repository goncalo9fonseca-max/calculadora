def somar(a, b):
    return a + b

def subtrair(a, b):
    return a - b

def multiplicar(a, b):
    return a * b

def dividir(a, b):
    if b == 0:
        return "Erro: não se pode dividir por zero"
    return a / b

print("Calculadora simples")
print("Operações: + - * /")

a = float(input("Primeiro número: "))
op = input("Operação (+, -, *, /): ")
b = float(input("Segundo número: "))

if op == "+":
    resultado = somar(a, b)
elif op == "-":
    resultado = subtrair(a, b)
elif op == "*":
    resultado = multiplicar(a, b)
elif op == "/":
    resultado = dividir(a, b)
else:
    resultado = "Operação inválida"

print("Resultado:", resultado)
