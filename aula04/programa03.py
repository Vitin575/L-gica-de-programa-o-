"""
    Sistemas: calculadora
"""



print(30*"-", "calculadora", 30*"-" )
print('1. Soma' )
print('2. subtracao' )
print('3. Multiplicação' )
print('4. Divisão' )
opcao = input('Digite a operação: (+,-,/,*) ')
num1 = int(input('Digite o primeiro número: '))
num2 = int(input('Digite o segundo número: '))

match opcao:
    case '1':
        resultado = num1 + num2
        print(f'{num1} + {num2} = {resultado}')
    case '2':
        resultado = num1 - num2
        print(f'{num1} - {num2} = {resultado}')
    case '3':
        if num1 != 0 and num2 != 0:
            resultado = num1 / num2
            print(f'{num1} / {num2} = {resultado}')
    case '4':
        resultado = num1 * num2
        print(f'{num1} * {num2} = {resultado}')