import numpy as np 



# 1. Crie um array de 10 números inteiros e mostre apenas os pares

array = np.arange(10)
pares = array[array % 2 == 0]
print("Números pares no array:", pares)
# Saída esperada: Números pares no array: [0 2 4 6 8]

#  2. Gere uma matriz 3x3 com valores de 1 a 9 e exiba a diagonal principal

matriz = np.arange(1, 10).reshape(3, 3)
diagonal_principal = np.diag(matriz)
print("Diagonal principal da matriz:\n", diagonal_principal)
# Saída esperada: Diagonal principal da matriz:
# [1 5 9]

# 3. Calcule média, máximo e mínimo de um array de notas

notas = np.array([7.5, 8.0, 6.5, 9.0, 5.5])
media = np.mean(notas)
maximo = np.max(notas)
minimo = np.min(notas)
print(f"Média: {media}, Máximo: {maximo}, Mínimo: {minimo}")
# Saída esperada: Média: 7.3, Máximo: 9.0, Mínimo: 5.5


# 4. Crie dois arrays e realize operações matemáticas entre eles

array1 = np.array([1, 2, 3])
array2 = np.array([4, 5, 6])
soma = array1 + array2
divisão = array1 * array2
subt = array1 - array2
multipli = array1 / array2

print("Soma dos arrays:", soma)
print("Divisão dos arrays:", divisão)
print("Subtração dos arrays:", subt)
print("Multiplicação dos arrays:", multipli)
# Saída esperada: Soma dos arrays: [5 7 9]
# Produto dos arrays: [ 4 10 18]


# 5. Gere 50 números igualmente espaçados entre 0 e 5 e mostre o primeiro e último elemento

numeros_espacados = np.linspace(0, 5, 50)
primeiro_elemento = numeros_espacados[0]
ultimo_elemento = numeros_espacados[-1]
print("Primeiro elemento:", primeiro_elemento)
print("Último elemento:", ultimo_elemento)
# Saída esperada: Primeiro elemento: 0.0
# Último elemento: 5.0
