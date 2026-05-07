'''
    Manipulação de arquivo: Percorrer os meus direitos, encontrar o arquivoo passar o comando de abertura de arquivo, passar
    o comando de ação.

    arquivo = open('arquivo.txt', 'modo de ação')

    modo de ação:
    - "r" : leitura de arquivo
    - "w" : escrita de arquivo (gera um novo arquivo ou sobrescreve um existente)
    - "a" : adiciona conteudo
    - "x" : criar um arquivo, mas se ele já existir, gera um erro
    - "b" : modo binário (para arquivos não-texto)
    - "t" : texto
'''
#criando e escrevendo um arquivo
arquivo = open('primeiro arquivo.txt', 'w')
arquivo.write('Ola mundo! Este e o meu primeiro arquivo.')
arquivo.close()

#   lendo arquivo
arquivo = open('primeiro arquivo.txt', 'r')
conteudo = arquivo.read()
print(conteudo)
arquivo.close()

#   aplicando boa pratica
with open('primeiro arquivo.txt', 'r') as arquivo:
    conteudo = arquivo.read()
    print(conteudo)

#   arquivo com multiplas escritas
with open('alunos.txt', 'a') as arquivo:
    arquivo.write('Ana\n')
    arquivo.write('Bruna\n')
    arquivo.write('Carla\n')
    arquivo.write('Gomes\n')
    arquivo.write('Joao\n') 
    arquivo.write('Karython\n')

#   lendo arquivo linha por linha
with open('alunos.txt', 'r') as arquivo:
    for linha in arquivo:
        print(linha)
#   usando lista para escrever no arquivo
frutas = ['banana', 'abacaxi', 'melancia', 'manga', 'caju']

with open('frutas.txt', 'w') as arquivo:
    for f in frutas:
        arquivo.write(f + '\n')

#converter o arquivo em uma lista
with open('frutas.txt', 'r') as arquivo:
    linhas = arquivo.readlines()
    print(type(linhas))
    print(linhas)

#   saída ['banana\n', 'abacaxi\n', 'melancia\n', 'manga\n', 'caju\n']

#   limpar a quebra de linha
with open('frutas.txt', 'r') as arquivo:
    for linha in arquivo:
        print(linha.strip())


#   exemplo para cadastro

while True:
    nome = input(' Digite seu nome: ').title()

    with open('cadastro.txt', 'a') as arquivo:
        arquivo.write(nome + '\n')

    sair = input('Deseja sair? (s/n) ').lower()
    if sair == 's':
        break
    