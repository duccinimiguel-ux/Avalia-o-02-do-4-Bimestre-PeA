################################################################
# Descrição: Construir um programa que leia 15 elementos         #
# numéricos inteiros em uma matriz A de uma dimensão do tipo     #
# vetor. Construir uma matriz B de mesmo tipo e dimensão, em     #
# que cada elemento seja o fatorial do elemento correspondente   #
# armazenado na matriz A. Apresentar os elementos da matriz B  #
# ordenados de forma crescente.                                #
# Parâmetros de entrada: 15 números inteiros.                    #
# Valores de saída: Elementos da matriz B (fatoriais) ordenados  #
# de forma crescente.                                          #
# Autor: Miguel Duccini Cunha de Freitas #
################################################################

import math

matriz_a = []
print("Digite 15 números inteiros:")
for i in range(15):
    num = int(input(f"Elemento {i + 1}: "))
    matriz_a.append(num)

matriz_b = []
for num in matriz_a:
    if num < 0:
        matriz_b.append(0)
    else:
        matriz_b.append(math.factorial(num))

matriz_b.sort()

print("\n--- Resultados ---")
print("Matriz B ordenada crescentemente:", matriz_b)