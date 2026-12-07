################################################################
# Descrição: Construir um programa que leia uma matriz A de uma  #
# dimensão do tipo vetor com 30 elementos do tipo inteiro. Ao    #
# final do programa, apresentar a quantidade de valores pares  #
# e ímpares existentes na referida matriz.                      #
# Parâmetros de entrada: 30 números inteiros.                    #
# Valores de saída: Quantidade de números pares e ímpares        #
# encontrados na matriz.                                       #
# Autor: Miguel Duccini Cunha de Freitas #
################################################################

matriz_a = []
print("Digite 30 números inteiros:")
for i in range(30):
    num = int(input(f"Elemento {i + 1}: "))
    matriz_a.append(num)

pares = 0
impares = 0

for num in matriz_a:
    if num % 2 == 0:
        pares += 1
    else:
        impares += 1

print("\n--- Resultados ---")
print(f"Quantidade de valores pares: {pares}")
print(f"Quantidade de valores ímpares: {impares}")