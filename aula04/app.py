#for

#laço de for, ele é finito: quando eu sei o numero de repetições
#frutas = ['melancia', 'abacaxi', 'melão', 'pera']
#fruta = 'melancia'
#for f in fruta:
    #print(f)

#for range(inicio, fim, salto)

#for i in range(1,20,2):
    #print("Repeti")

#num = int(input('Digite um numero para saber sua tabuada'))

#for i in range(11):
    #print(f"{i} X {num} = {i * num}")

lista_nomes = ('cintra', 'tanaka', 'ribeiro', 'faleiros', 'augusto', 'bianca', 'cavalcanti', 'alves',
                'erick', 'filipe', 'gabriel alvez', 'gustavo', 'jhonny', 'joão', 'josé', 'laura', 'lucas',
                  'madu', 'matheus fernandes', 'nonato', 'miguel', 'nicollas', 'barbosa', )
for  i, nome in enumerate(lista_nomes):
    print(f'{i+1}º  {nome}')  

nome_buscar = input("Digite um nome para buscar: ").title()

if 'Vitor Fernando Barbosa Lemes' in lista_nomes:
    print('Usuário encontrado')