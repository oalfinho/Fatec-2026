# 41.Solicite um número n e calcule o fatorial dele.

print('Exercício 41: Solicite um número n e calcule o fatorial dele.')
n = int(input('Digite um número: '))
fatorial = 1
for i in range(1, n + 1):
    fatorial *= i
print(f'O fatorial de {n} é {fatorial}.')

# 42.Solicite um número n e exiba a sequência de Fibonacci até o n-ésimo termo.

print('Exercício 42: Solicite um número n e exiba a sequência de Fibonacci até o n-ésimo termo.')
n = int(input('Digite um número: '))
fibonacci = [0, 1]
for i in range(2, n):
    fibonacci.append(fibonacci[i - 1] + fibonacci[i - 2])
print(f'A sequência de Fibonacci até o {n}-ésimo termo é: {fibonacci}')

# 43.Solicite um número n e verifique se ele é primo.
# 44.Solicite dois números e calcule o MDC (máximo divisor comum) usando subtrações 
# sucessivas.
# 45.Solicite um número n e verifique se ele é perfeito (soma dos divisores = n).
# 46.Solicite um número n e exiba a soma dos dígitos dele.
# 47.Solicite um número e inverta os dígitos (ex.: 123 → 321).
# 48.Solicite uma senha numérica e repita a solicitação até o usuário digitar corretamente.
# 49.Simule uma calculadora simples (soma, subtração, multiplicação, divisão).
# 50.Simule um caixa eletrônico (como no exercício que você mostrou, decompondo notas)

print('Exercício 43: Solicite um número n e verifique se ele é primo.')
n = int(input('Digite um número: '))
is_prime = True
if n <= 1:
    is_prime = False
else:
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            is_prime = False
            break
if is_prime:
    print(f'{n} é um número primo.')
else:
    print(f'{n} não é um número primo.')
    
    
print('Exercício 44: Solicite dois números e calcule o MDC (máximo divisor comum) usando subtrações sucessivas.')
a = int(input('Digite o primeiro número: '))
b = int(input('Digite o segundo número: '))
while a != b:
    if a > b:
        a -= b
    else:
        b -= a
print(f'O MDC é {a}.')

print('Exercício 45: Solicite um número n e verifique se ele é perfeito (soma dos divisores = n).')
n = int(input('Digite um número: '))
divisors_sum = 0
for i in range(1, n):
    if n % i == 0:
        divisors_sum += i
if divisors_sum == n:
    print(f'{n} é um número perfeito.')
else:
    print(f'{n} não é um número perfeito.')
    
    
print('Exercício 46: Solicite um número n e exiba a soma dos dígitos dele.')
n = input('Digite um número: ')
digits_sum = sum(int(digit) for digit in n)
print(f'A soma dos dígitos de {n} é {digits_sum}.')

print('Exercício 47: Solicite um número e inverta os dígitos (ex.: 123 → 321).')
n = input('Digite um número: ')
inverted = n[::-1]
print(f'O número invertido é {inverted}.')

print('Exercício 48: Solicite uma senha numérica e repita a solicitação até o usuário digitar corretamente.')
senha_correta = '1234'  # Exemplo de senha correta
while True:
    senha = input('Digite a senha: ')
    if senha == senha_correta:
        print('Senha correta!')
        break
    else:
        print('Senha incorreta. Tente novamente.')
        
print('Exercício 49: Simule uma calculadora simples (soma, subtração, multiplicação, divisão).')
while True:
    print('Operações disponíveis: +, -, *, /')
    operacao = input('Digite a operação (ou "sair" para encerrar): ')
    if operacao == 'sair':
        print('Encerrando a calculadora.')
        break
    num1 = float(input('Digite o primeiro número: '))
    num2 = float(input('Digite o segundo número: '))
    
    if operacao == '+':
        resultado = num1 + num2
    elif operacao == '-':
        resultado = num1 - num2
    elif operacao == '*':
        resultado = num1 * num2
    elif operacao == '/':
        if num2 != 0:
            resultado = num1 / num2
        else:
            print('Erro: Divisão por zero não é permitida.')
            continue
    else:
        print('Operação inválida. Tente novamente.')
        break
    
    print(f'O resultado de {num1} {operacao} {num2} é {resultado}.')
    
    
print('Exercício 50: Simule um caixa eletrônico (como no exercício que você mostrou, decompondo notas)')
valor = int(input('Digite o valor a ser sacado: '))
notas = [100, 50, 20, 10, 5, 2, 1]
print('Notas necessárias para o saque:')
for nota in notas:
    quantidade = valor // nota
    if quantidade > 0:
        print(f'{quantidade} nota(s) de {nota}')
    valor %= nota
