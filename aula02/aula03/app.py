# NOTE: Boletim Escolar

import os

os.system("cls")

print("Boletim Escolar")
lista_notas = []
nome = input("Digite o nome do aluno: ").title()
curso = input("digite o curso").upper()

while True:
	nota = input("digite uma nota: ")
	nota = float(nota)
	lista_notas.append(nota)
	print(lista_notas)
	opcao = input("Deseja adiconar mais notas? (Enter - continua | n - não)").lower()
	if opcao == "n":
		break
media = sum(lista_notas) / len(lista_notas)
print(media)