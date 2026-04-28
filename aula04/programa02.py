'''
    programa 01 - Aula04 - 28/04
    prof: karython Gomes
    Turma 2º Desenvolvimento de Sistemas

    Sistema de sorteio 2.0
'''

import random
import time
import os
lista_nomes = []
lista_sorteados = []
print(30*"-","Bem vindo ao Sistemas de Sorteio")


while True:
    nome = input("Digite um nome para ser sorteado: ").title()
    lista_nomes.append(nome)
    opcao = input ("Deseja adicionar mais? (s - Sim) ou enter para parar!").lower()

    if opcao != "s":
        break

if not lista_nomes:
    print('A lista de nomes está vazia')
else:
    while True:
        nome_sorteado = random.choice(lista_nomes)
        lista_nomes.remove(nome_sorteado)
        lista_sorteados.append(nome_sorteado)
        os.system('cls')

        for i in range(5, 0, -1):
            time.sleep(1)
            os.system('cls')
            print(f'Contagem regressiva...{i}')

        print(f'O sorteado foi: {nome_sorteado}')
        sortear_novamente = input('Deseja sortear outro nome? (s - Sim | n - Não)')
        if sortear_novamente == 'n' or not lista_nomes:
            break

print(lista_sorteados)
print('Fim do programa')