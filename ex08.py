################################################################
# Descrição: Elaborar um programa que leia uma matriz A de uma   #
# dimensão com dez elementos inteiros. Construir uma matriz C    #
# de duas dimensões com três colunas, sendo a primeira coluna   #
# da matriz C formada pelos elementos da matriz A somados com   #
# 5, a segunda coluna seja formada pelo valor do cálculo da      #
# fatorial de cada elemento correspondente da matriz A e a       #
# terceira e última coluna pelos quadrados dos elementos       #
# correspondentes da matriz A. Apresentar a matriz C.          #
# Parâmetros de entrada: 10 elementos inteiros para a matriz A.#
# Valores de saída: Matriz C bidimensional estruturada com 3     #
# colunas (A+5, Fatorial de A, A²).                            #
# Autor: Miguel Duccini Cunha de Freitas #
################################################################

import math

matriz_a = []
print("Digite 10 elementos inteiros para a matriz A:")
for i in range(10):
    matriz_a.append(int(input(f"Elemento {i + 1}: ")))

matriz_c = []
for val in matriz_a:
    coluna_1 = val + 5
    coluna_2 = math.factorial(val) if val >= 0 else 0
    coluna_3 = val ** 2
    matriz_c.append([coluna_1, coluna_2, coluna_3])

print("\n--- Resultados (Matriz C - 3 Colunas) ---")
print(f"{'Col 1 (A+5)':<12} | {'Col 2 (Fatorial)':<16} | {'Col 3 (A²)'}")
print("-" * 46)
for linha in matriz_c:
    print(f"{linha[0]:<12} | {linha[1]:<16} | {linha[2]}")