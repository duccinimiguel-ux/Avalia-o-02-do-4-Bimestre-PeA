################################################################
# Descrição: Escrever um programa que leia duas matrizes A e B   #
# do tipo vetor com elementos do tipo STRING, sendo a matriz A #
# com 10 elementos e a matriz B com 15 elementos. Construir uma  #
# matriz C, sendo essa a junção das matrizes A e B. Desta        #
# forma, a matriz C deve ter a capacidade de armazenar 25        #
# elementos. Apresentar os elementos da matriz C, em ordem       #
# decrescente.                                                 #
# Parâmetros de entrada: 10 strings para A e 15 strings para B.  #
# Valores de saída: Elementos da matriz C unida e em ordem       #
# decrescente (alfabética reversa).                            #
# Autor: Miguel Duccini Cunha de Freitas #
################################################################

matriz_a = []
print("Digite 10 strings para a matriz A:")
for i in range(10):
    matriz_a.append(input(f"A[{i + 1}]: "))

matriz_b = []
print("\nDigite 15 strings para a matriz B:")
for i in range(15):
    matriz_b.append(input(f"B[{i + 1}]: "))

matriz_c = matriz_a + matriz_b
matriz_c.sort(reverse=True)

print("\n--- Resultados ---")
print("Matriz C em ordem decrescente:", matriz_c)