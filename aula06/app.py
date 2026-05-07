lista = ['gomes', 'fulano', 'ciclano', 'beltrano', 'maria', 'pedro']

print(lista)

#imprimindo valor especifico da lista
print(lista[0])

#imprimindo ultimo indice
print(lista[-1])

#imprimir intervalo
print(lista[2:4])

# ordenar essa lista
#lista.sort()

#adicionando na lista
lista.append('Karython')

#inserindo em posição especifica
lista.insert(2, "joao")

#inserindo varios valores
lista.extend({'ana','beatriz','david','roberto'})

numeros = []

#adicionando de forma dinamica
for i in range(10):
    numeros.append(i * 2)
    print(numeros)

#for i in range(len(lista)):
    #print(f'{i+1}º valor da lista: {lista{i}}')

# removendo item de lista
print(f'Lista antes de remover {lista}')

#pop - remove pelo indice
lista.pop(0)

#removendo pelo valor, (remove a primeira ocorrenciea)
lista.remove('ciclano')

lista_numeros = [ n for n in range(1,11)]
#removendo intervalo de valores
del lista_numeros[2:4]

print(f'Lista depois de remover {lista_numeros}')
listanomes = ['gomes', 'fulano', 'ciclano', 'beltrano', 'maria', 'pedro']
#alterando valor da lista
listanomes[1] = 'lucas'

print(listanomes)

numeros = [1,2,3,4,5,6,7,8,9,10]
for i in range(len(numeros)):
    if numeros[i] > 5:
        numeros[i] = numeros[i] = 2
        print(numeros)
numeros2 = [10,20,30,40,50]

#list compreheision
numeros2 = [n * 2 if n > 20 else n for n in numeros2]
print(numeros2)