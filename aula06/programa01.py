'''
1. crie um programa que o usuario possa digitar quantos números quiser e ao terminar imprima a lista em ordem crescente.
'''
numeros = []

while True:
    entrada = input("Digite um número (ou 'sair' para terminar): ")

    if entrada == 'sair':
        break
    else:
        numeros.append(float(entrada))

n = len(numeros)

for i in range(n):
    for j in range(0, n - i - 1):
        if numeros[j] > numeros[j + 1]:
            temp = numeros[j]
            numeros[j] = numeros[j + 1]
            numeros[j + 1] = temp
        else:
            pass  

print("Lista em ordem crescente:")
print(numeros)

#2. crie um programa que o usuario possa digitar a quantidade desejada de notas de um determinado aluno(nota minima 0 e 
#nota maxima 10) e o programa calcula a media desse aluno, e ao final imprima se o aluno está (aprovado >= 7 reprovado recuperação >= 5).
notas = []

while True:
    entrada = input("Digite uma nota (ou 'sair'): ")

    if entrada.lower() == "sair":
        print("Encerrando...")
        break

    try:
        entrada = int(entrada)

        if entrada > 10:
            print("Nota inválida. Digite um número entre 0 e 10.")
        elif entrada >= 0:
            notas.append(entrada)
        else:
            print("Nota inválida. Digite um número entre 0 e 10.")

    except ValueError:
        print("Digite um número válido ou 'sair'.")

if len(notas) > 0:
    media = sum(notas) / len(notas)
    print(f"Média: {media:.2f}")

    if media >= 7:
        print("Aprovado")
    elif media >= 5:
        print("Recuperação")
    else:
        print("Reprovado")
else:
    print("Nenhuma nota foi informada.")
