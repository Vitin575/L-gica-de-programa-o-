'''
    Desenvolva um sistema de gerenciamento de veiculos, permita cadastrar o veiculo pegando do usuario os seguintes dados:
      (marca, modelo, preço)

    -os dados devem ser armazenados em um arquivo.
    -o usuario deve poder cadastrar quantos veiculos quiser sem ter que rodar o programa novamente.
    -deve ter a opção de ler os carros existentes.
    -devem ser cadastrados em um arquivo .json e usar dicionario
'''
import time
import os

arquivo = 'carros.txt'

def salvar_carros(carros):
    with open(arquivo, 'w', encoding='utf-8') as f:
        for carro in carros:
            f.write(f"{carro['id']},{carro['modelo']},{carro['preco']},{carro['marca']}\n")

def carregar_carros():
    carros = []
    if os.path.exists(arquivo):
        with open(arquivo, 'r', encoding='utf-8') as f:
            for linha in f:
                linha = linha.strip()
                if linha:
                    partes = linha.split(',')
                    carro = {
                        'id': int(partes[0]),
                        'modelo': partes[1],
                        'preco': float(partes[2]),
                        'marca': partes[3]
                    }
                    carros.append(carro)
    return carros

carros = carregar_carros()
proximo_id = max(c['id'] for c in carros) + 1 if carros else 1

os.system('cls')
while True:
    print("====== Sistema de carros ======")
    print('1 - Cadastrar carro')
    print('2 - Listar carros')
    print('3 - Atualizar carro')
    print('4 - Deletar carro')
    print('0 - Sair')

    opcao = input("Escolha uma opção: ")

    if opcao == '1':
        modelo = input("Digite o modelo do carro: ").title()
        preco = float(input("Digite o preço do carro: ").replace(',', '.'))
        marca = input("Digite a marca do carro: ").title()

        carro = {
            'id': proximo_id,
            'modelo': modelo,
            'preco': preco,
            'marca': marca
        }

        carros.append(carro)
        proximo_id += 1
        salvar_carros(carros)
        print("✅ Carro cadastrado com sucesso!")

    elif opcao == '2':
        if not carros:
            print("Nenhum carro cadastrado.")
        else:
            print("\nLista de carros:")
            for carro in carros:
                print(f"ID: {carro['id']}, Modelo: {carro['modelo']}, Preço: R${carro['preco']:.2f}, Marca: {carro['marca']}")

    elif opcao == '3':
        if not carros:
            print("Nenhum carro cadastrado.")
        else:
            print("\nLista de carros:")
            for carro in carros:
                print(f"ID: {carro['id']}, Modelo: {carro['modelo']}, Preço: R${carro['preco']:.2f}, Marca: {carro['marca']}")

            id_busca = int(input("Digite o ID do carro para atualizar: "))
            encontrado = False
            for carro in carros:
                if carro['id'] == id_busca:
                    carro['modelo'] = input("Digite o novo modelo do carro: ").title()
                    carro['preco'] = float(input("Digite o novo preço do carro: ").replace(',', '.'))
                    carro['marca'] = input("Digite a nova marca do carro: ").title()

                    salvar_carros(carros)
                    print("✅ Carro atualizado com sucesso!")
                    encontrado = True
                    break
            if not encontrado:
                print("❌ Carro não encontrado.")

    elif opcao == '4':
        if not carros:
            print("Nenhum carro cadastrado.")
        else:
            print("\nLista de carros:")
            for carro in carros:
                print(f"ID: {carro['id']}, Modelo: {carro['modelo']}, Preço: R${carro['preco']:.2f}, Marca: {carro['marca']}")

            id_busca = int(input("Digite o ID do carro para deletar: "))
            encontrado = False
            for carro in carros:
                if carro['id'] == id_busca:
                    carros.remove(carro)
                    salvar_carros(carros)
                    print("✅ Carro deletado com sucesso!")
                    encontrado = True
                    break
            if not encontrado:
                print("❌ Carro não encontrado.")

    elif opcao == '0':
        print("Saindo do sistema...")
        time.sleep(2)
        total = 20
        for i in range(total + 1):
            porcentagem = (i / total) * 100
            barra = "✅" * i + "-" * (total - i)
            print(f'\r[{barra}] {porcentagem:.2f}%', end="")
            time.sleep(0.2)
        break

    else:
        print("❌ Opção inválida. Tente novamente.")