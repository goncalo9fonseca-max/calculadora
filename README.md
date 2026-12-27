# Calculadora simples

Calculadora de linha de comandos em Python. Faz somas, subtrações, multiplicações, divisões, potências e raízes quadradas, e guarda o histórico das contas.

## Como usar

1. Corre o programa:
   `python calculadora.py`
2. Escolhe **1** para fazer uma conta e escreve os números e a operação.
   - Operações: `+`, `-`, `*`, `/`, `^` (potência) e `r` (raiz quadrada, só usa o primeiro número).
3. Escolhe **2** para ver o histórico de contas.
4. Escolhe **3** para sair.

O histórico fica guardado no ficheiro `historico.json`, por isso continua disponível na próxima vez que abrires a calculadora.

## Testes

Para correr os testes:

1. Instala o pytest:
   `sudo pacman -S python-pytest`
2. Corre:
   `pytest`

Se todos passarem, aparece `14 passed`.

## O que aprendi
- Guardar o histórico em JSON
- Acrescentar operações sem alterar o resto do programa
- Tratar erros como raízes de números negativos
- Escrever testes para cada operação
