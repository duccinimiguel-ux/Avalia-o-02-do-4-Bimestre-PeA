################################################################
# Descrição: Elaborar um programa que leia duas matrizes A e B   #
# do tipo vetor com 15 elementos inteiros cada. Construir duas   #
# outras matrizes C e D de mesmo tipo. Cada elemento da matriz   #
# C deve ser o somatório acumulado do elemento correspondente   #
# da matriz A, e cada elemento da matriz D deve ser o fatorial #
# do elemento correspondente da matriz B. Em seguida construir #
# uma matriz E, que deve conter a diferença dos elementos das  #
# matrizes C e D com a soma dos elementos das matrizes A e B.    #
# Apresentar os elementos da matriz E em ordem crescente.      #
# Parâmetros de entrada: 15 inteiros para A e 15 inteiros      #
# para B.                                                      #
# Valores de saída: Elementos da matriz E ordenados de forma     #
# crescente.                                                   #
# Autor: Miguel Duccini Cunha de Freitas #
################################################################

import math

matriz_a = []
print("Digite 15 elementos inteiros para a matriz A:")
for i in range(15):
    matriz_a.append(int(input(f"A[{i + 1}]: ")))

matriz_b = []
print("\nDigite 15 elementos inteiros para a matriz B:")
for i in range(15):
    matriz_b.append(int(input(f"B[{i + 1}]: ")))

matriz_c = []
soma_acumulada = 0
for val in matriz_a:
    soma_acumulada += val
    matriz_c.append(soma_acumulada)

matriz_d = []
for val in matriz_b:
    if val < 0:
        matriz_d.append(0)
    else:
        matriz_d.append(math.factorial(val))

matriz_e = []
for i in range(15):
    diferenca_cd = matriz_c[i] - matriz_d[i]
    soma_ab = matriz_a[i] + matriz_b[i]
    matriz_e.append(diferenca_cd - soma_ab)

matriz_e.sort()

print("\n--- Resultados ---")
print("Matriz E em ordem crescente:", matriz_e)