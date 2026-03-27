print('Lista de Exercícios 03 - Arthur\n')

print('Parte 4: Combinação de seleção e repetição \n')

print('Atenção: Os mesmos 5 números serão utilizados nos 3 primeiros exercicios. Para os demais, serão solicitados novos números.')
print('Exercício 1: Solicite 5 números e exiba o maior deles.')
numeros = []
for _ in range(5):
    numero = int(input('Digite um número: '))
    numeros.append(numero)
print(f'O maior número é {max(numeros)}')

print('Exercício 2: Solicite 5 números e exiba o menor deles.')
print(f'O menor número é {min(numeros)}')

print('Exercício 3: Solicite 5 números e exiba a média.')
print(f'A média é {sum(numeros) / len(numeros)}')

print('Atenção: Os mesmos 10 números serão utilizados nos próximos 2 exercicios. Para os demais, serão solicitados novos números.')
print('Exercício 4: Solicite 10 números e conte quantos são pares.')
pares = 0
for _ in range(10):
    numero = int(input('Digite um número: '))
    if numero % 2 == 0:
        pares += 1
print(f'Quantidade de números pares: {pares}')

print('Exercício 5: Solicite 10 números e conte quantos são positivos.')
positivos = 0
for _ in range(10):
    numero = int(input('Digite um número: '))
    if numero > 0:
        positivos += 1
print(f'Quantidade de números positivos: {positivos}')

print('Exercício 6: Solicite um número n e exiba os n primeiros números pares.')
n = int(input('Digite um número: '))
print(f'Os {n} primeiros números pares são:')
for i in range(1, n + 1):
    print(2 * i)

print('Exercício 7: Solicite um número n e exiba a soma apenas dos ímpares até n.')
n = int(input('Digite um número: '))
soma = 0
for i in range(1, n + 1):
    if i % 2 != 0:
        soma += i
print(f'A soma dos números ímpares de 1 a {n} é {soma}')

print('Exercício 8: Solicite um número n e exiba quantos números entre 1 e n são múltiplos de 7.')
n = int(input('Digite um número: '))
multiplos = 0
for i in range(1, n + 1):
    if i % 7 == 0:
        multiplos += 1
print(f'Quantidade de números múltiplos de 7: {multiplos}')

print('Exercício 9: Solicite um número n e exiba a tabuada de todos os números de 1 até n.')
n = int(input('Digite um número: '))
for i in range(1, n + 1):
    print(f'Tabuada do {i}:')
    for j in range(1, 11):
        print(f'{i} x {j} = {i * j}')

print('Exercício 10: Solicite números até que o usuário digite 0 e exiba a soma deles.')
soma = 0
while True:
    numero = int(input('Digite um número (ou 0 para sair): '))
    if numero == 0:
        break
    soma += numero
print(f'A soma dos números digitados é {soma}')