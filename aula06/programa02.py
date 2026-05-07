'''
    Desenvolva um sistema de gerenciamento de carros com reabilitação 

'''

import time
import os

carros = []
proximo_id = 1

os.system('cls')
while True:
    print("====== Sistema de carros ======")
    print('1 - Cadastrar carro')
    print('2 - Listar carros')
    print('3 - atualizar carro')
    print('4 - Deletar carro')
    print('0 - sair')

    opcao = input("Escolha uma opção: ")

    #criar
    if opcao == '1':
        modelo = input("Digite o modelo do carro: ").title()
        preco = float(input("Digite o preço do carro: "))
        marca = input("Digite a marca do carro: ").title()

        carro = {
            'id'        : proximo_id,
            'modelo'    : modelo,
            'preco'     : preco,
            'marca'     : marca
        }

        carros.append(carro)
        proximo_id += 1
        print("✅Carro cadastrado com sucesso!") 
        #read
    elif opcao == '2':
            if not carros:
                print("Nenhum carro cadastrado.")
            else:
                print("\nLista de carros:")
                for carro in carros:
                    print(f"ID: {carro['id']}, Modelo: {carro['modelo']}, Preço: R${carro['preco']:.2f}, Marca: {carro['marca']}")
    #update
    elif opcao == '3':
            print("\nLista de carros:")
            print(f"ID: {carro['id']}, Modelo: {carro['modelo']}, Preço: R${carro['preco']:.2f}, Marca: {carro['marca']}")
            id_busca = int(input("Digite o ID do carro para deletar: "))

            encontrado = False
            for carro in carros:
                if carro['id'] == id_busca:
                    novo_modelo = input("Digite o novo modelo do carro: ").title()
                    novo_preco = float(input("Digite o novo preço do carro: ").replace(',', '.'))
                    nova_marca = input("Digite a nova marca do carro: ").title()

                    carro['modelo'] = novo_modelo
                    carro['preco'] = novo_preco
                    carro['marca'] = nova_marca

                    print("✅Carro atualizado com sucesso!")
                    encontrado = True
                    break
            if not encontrado:
                print("❌Carro não encontrado.")
    #delete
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
                print("✅Carro deletado com sucesso!")
                encontrado = True
                break
            if not encontrado:
                print("❌Carro não encontrado.")

    #sair
    elif opcao == '0':
        print("saindo do sistema...")
        time.sleep(2)
        total = 20
        for i in range(total + 1):
            porcentagem = (i / total) * 100
            barra ="✅" * i + "-" * (total - i)
            print(f'\r[{barra}] {porcentagem:.2f}%', end="")
            time.sleep(0.2)
        break

    else:
        print("❌ Opção inválida. Tente novamente.")