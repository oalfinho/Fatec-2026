print('Lista de Exercícios 03 - Arthur\n')

print('Parte 2: If/Else \n')

print('Exercício 1: Solicite um número e informe se ele é par ou ímpar.')
numero = int(input('Digite um número: '))
if numero % 2 == 0:
   print(f'O número {numero} é par')
else: 
   print(f'O número {numero} é ímpar')    

print('Exercício 2: Peça um número e informe se ele é positivo, negativo ou zero.')
numero = float(input('Digite um número: '))
if numero > 0:
   print(f'O número {numero} é positivo')
elif numero < 0:
   print(f'O número {numero} é negativo')
else:
   print(f'O número {numero} é zero')

print('Exercício 3: Peça dois números e exiba o maior.')
numero1 = float(input('Digite o primeiro número: '))
numero2 = float(input('Digite o segundo número: '))
if numero1 > numero2:
   print(f'O maior número é {numero1}')
elif numero2 > numero1:
   print(f'O maior número é {numero2}')
else:
   print('Os números são iguais')

print('Exercício 4: Peça três números e exiba o menor.')
numero1 = float(input('Digite o primeiro número: '))
numero2 = float(input('Digite o segundo número: '))
numero3 = float(input('Digite o terceiro número: '))
if numero1 < numero2 and numero1 < numero3:
   print(f'O menor número é {numero1}')
elif numero2 < numero1 and numero2 < numero3:
   print(f'O menor número é {numero2}')
elif numero3 < numero1 and numero3 < numero2:
   print(f'O menor número é {numero3}')
else:
   print('Há números iguais, não é possível determinar o menor')

print('Exercício 5: Solicite a idade de uma pessoa e informe se ela é maior de idade (≥ 18).')
idade = int(input('Digite a idade da pessoa: '))
if idade >= 18:
   print('A pessoa é maior de idade')
else:
   print('A pessoa é menor de idade')

print('Exercício 6: Peça uma nota de 0 a 10 e informe se está aprovado (≥ 7).')
nota = float(input('Digite a nota (0 a 10): '))
if nota >= 7:
   print('Aprovado')
else:
   print('Reprovado')

print('Exercício 7: Solicite um número e verifique se está entre 1 e 100.')
numero = float(input('Digite um número: '))
if 1 <= numero <= 100:
   print(f'O número {numero} está entre 1 e 100')
else:
   print(f'O número {numero} não está entre 1 e 100')

print('Exercício 8: Solicite três notas e informe se a média é suficiente para aprovação.')
nota1 = float(input('Digite a nota da primeira prova: '))
nota2 = float(input('Digite a nota da segunda prova: '))
nota3 = float(input('Digite a nota da terceira prova: '))
media = (nota1 + nota2 + nota3) / 3
if media >= 7:
   print(f'A média {media:.2f} é suficiente para aprovação')
else:
   print(f'A média {media:.2f} não é suficiente para aprovação')

print('Exercício 9: Solicite um ano e verifique se é bissexto (divisível por 4 e não por 100, ou divisível por 400).')
ano = int(input('Digite um ano: '))
if (ano % 4 == 0 and ano % 100 != 0) or (ano % 400 == 0):
   print(f'O ano {ano} é bissexto')
else:
   print(f'O ano {ano} não é bissexto')

print('Exercício 10: Solicite dois números e exiba a diferença absoluta entre eles.')
numero1 = float(input('Digite o primeiro número: '))
numero2 = float(input('Digite o segundo número: '))
diferenca = abs(numero1 - numero2)
print(f'A diferença absoluta entre {numero1} e {numero2} é {diferenca}')