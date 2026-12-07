################################################################
# Descrição: Escrever um programa que leia 25 elementos          #
# (valores reais) para temperaturas em graus Celsius e         #
# armazene esses valores em uma matriz A de uma dimensão do      #
# tipo vetor. Construir uma matriz B de mesmo tipo e dimensão, #
# em que cada elemento da matriz B deve ser a conversão da       #
# temperatura em graus Fahrenheit do elemento correspondente     #
# da matriz A. Apresentar os elementos das matrizes A e B.     #
# Parâmetros de entrada: 25 valores reais representando          #
# temperaturas em graus Celsius.                               #
# Valores de saída: Listas com os valores das temperaturas em    #
# Celsius (Matriz A) e Fahrenheit (Matriz B).                    #
# Autor: Miguel Duccini Cunha de Freitas #
################################################################

matriz_a = []
print("Digite 25 temperaturas em graus Celsius:")
for i in range(25):
    temp = float(input(f"Elemento {i + 1}: "))
    matriz_a.append(temp)

matriz_b = []
for c in matriz_a:
    f = (c * 9 / 5) + 32
    matriz_b.append(f)

print("\n--- Resultados ---")
print("Matriz A (Celsius):", matriz_a)
print("Matriz B (Fahrenheit):", matriz_b)