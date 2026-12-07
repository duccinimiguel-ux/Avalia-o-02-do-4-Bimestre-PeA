################################################################
# Descrição: Elaborar um programa que leia duas matrizes A e B   #
# de uma dimensão do tipo vetor com dez elementos inteiros     #
# cada. Construir uma matriz C de mesmo tipo e dimensão que    #
# seja formada pela soma dos quadrados de cada elemento        #
# correspondente das matrizes A e B. Apresentar a matriz C em  #
# ordem decrescente.                                           #
# Parâmetros de entrada: 10 números inteiros para a matriz A e   #
# 10 números inteiros para a matriz B.                         #
# Valores de saída: Matriz C (soma dos quadrados) em ordem       #
# decrescente.                                                 #
# Autor: Miguel Duccini Cunha de Freitas #
################################################################

matriz_a = []
print("Digite 10 elementos para a matriz A:")
for i in range(10):
    matriz_a.append(int(input(f"A[{i + 1}]: ")))

matriz_b = []
print("\nDigite 10 elementos para a matriz B:")
for i in range(10):
    matriz_b.append(int(input(f"B[{i + 1}]: ")))

matriz_c = []
for i in range(10):
    soma_q = (matriz_a[i] ** 2) + (matriz_b[i] ** 2)
    matriz_c.append(soma_q)

matriz_c.sort(reverse=True)

print("\n--- Resultados ---")
print("Matriz C em ordem decrescente:", matriz_c)