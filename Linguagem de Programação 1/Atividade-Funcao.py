print('atividade 1: criar uma função chamada "maior" que recebe dois números e mostra qual o maior')

num1 = float(input('Digite o primeiro número: '))
num2 = float(input('Digite o segundo número: '))
    
def maior(num1, num2):
    if num1 > num2:
        print(f'O maior número é {num1}')
    elif num2 > num1:
        print(f'O maior número é {num2}')
    else:
        print('Os números são iguais')
maior(num1, num2)

# Atividade 2        
print('atividade 2: criar uma função chamada "maior2" que recebe dois números e retorna qual o valor')

num1 = float(input('Digite o primeiro número: '))
num2 = float(input('Digite o segundo número: '))

def maior2(num1, num2):
    if num1 > num2:
        return num1
    elif num2 > num1:
        return num2
    else:
        return print('Os números são iguais')

resultado = maior2(num1, num2)
print(f'O maior número é {resultado}')
