################################################################
# Descrição: Elaborar um programa que leia uma matriz A de uma   #
# dimensão com seis elementos do tipo real. Construir uma        #
# matriz B, em que cada posição de índice ímpar da matriz B deve #
# ser atribuída com um elemento de índice par existente na     #
# matriz A e cada posição de índice par da matriz B deve ser     #
# atribuída com um elemento de índice ímpar existente na         #
# matriz A. Apresentar os elementos das duas matrizes.          #
# Parâmetros de entrada: 6 valores reais para a matriz A.        #
# Valores de saída: Elementos da matriz A e da matriz B          #
# construída conforme a regra de troca de índices.             #
# Autor: Miguel Duccini Cunha de Freitas #
################################################################

matriz_a = []
print("Digite 6 elementos reais para a matriz A:")
for i in range(6):
    matriz_a.append(float(input(f"Elemento {i + 1}: ")))

matriz_b = [0.0] * 6
for i in range(6):
    if i % 2 != 0:
        par_idx = i - 1
        matriz_b[i] = matriz_a[par_idx]
    else:
        impar_idx = i + 1
        if impar_idx < 6:
            matriz_b[i] = matriz_a[impar_idx]
        else:
            matriz_b[i] = matriz_a[i]

print("\n--- Resultados ---")
print("Matriz A:", matriz_a)
print("Matriz B:", matriz_b)