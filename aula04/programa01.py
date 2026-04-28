'''
    programa 01 - Aula04 - 28/04
    prof: karython Gomes
    Turma 2º Desenvolvimento de Sistemas

    Sistema de sorteio 1.0
'''

import os
import random

lista_nomes = ('cintra', 'tanaka', 'ribeiro', 'faleiros', 'augusto', 'bianca', 'cavalcanti', 'alves',
                'erick', 'filipe', 'gabriel alvez', 'gustavo', 'jhonny', 'joão', 'josé', 'laura', 'lucas',
                  'madu', 'matheus fernandes', 'nonato', 'miguel', 'nicollas', 'barbosa', 'jeronimo', 'pedro luca', )

lista_sorteados = []

nome_sorteado = random.choice(lista_nomes)

sorteados = 0
while sorteados < 5:
    nome_sorteado = random.choice(lista_nomes)
    print(f'Sorteado: {nome_sorteado}')
    lista_sorteados.append(nome_sorteado)
    print(f'Listas antes de remover {len (lista_nomes)}')
    lista_nomes.remove(nome_sorteado)
    print(f'Lista atualizada {len(lista_nomes)}')
    sorteados +=1

    for i in lista_sorteados:
        print(f'Lista de Sorteados {i}')

    sorteados +=1

print('Fim do Programa')