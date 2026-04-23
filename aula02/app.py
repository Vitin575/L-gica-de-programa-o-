""" 
    TIPOS DE DADOS
"""

str()
int()
bool()
float()

nome = "Karython Gomes"
idade = 27
altura = 1.75
professor = True

print("Nome: ",nome)
print("Idade: ",idade)
print("Altura: ",altura)
print("É Professor?",professor)
# variavel com valor definido
nome = "Karython Gomes"
idade = 27
altura = 1.75
professor = True

# entrada de dados
novo_nome = input("Digite o seu nome: ")

print("Nome:",nome)
print("Novo nome:",novo_nome)

nome = input("Digite seu nome")
data = input("Digite sua data de nascimento")
altura = input("Digite sua altura")
peso = input("Digite seu peso")
print("Olá", nome, "Seja bem-vindo ao sistema python")
print("Você nasceu no dia: ", data)
print("Você tem ", altura, "de altura")
print("seu peso atual é", peso)

print(type(nome))

