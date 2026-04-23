# NOTE: Boletim Escolar

# Importa uma lib
import os 

os.system("cls")


nome = input("Digite o nome do aluno: ").title()
turma = input("Digite o nome da turma: ").upper()
nota1 = input("Digite a primeira nota do aluno: ").replace(",",".")
nota2 = input("Digite a segunda nota: ").replace(",",".")
nota3 = input("Digite a terceira nota: ").replace(",",".")
nota4 = input("Digite a quarta nota: ").replace(",",".")
nota5 = input("Digite a quinta nota: ").replace(",",".")

nota1 = float(nota1)
nota2 = float(nota2)
nota3 = float(nota3)
nota4 = float(nota4)
nota5 = float(nota5)


media = (nota1 + nota2 + nota3 + nota4 + nota5)/5

resultado = None

if media >= 7:
    resultado = "Aprovado"
elif media >= 5:
    resultado = "Recuperação"
else:
    resultado = "reprovado"        

os.system("cls")
print(30*"-", "Boletim Escolar",30*"-")
print("nome do aluno: ", nome," | Turma: ", turma)
print("nota1: ", nota1)
print("nota2: ", nota2)
print("nota3: ", nota3)
print("nota4: ", nota4)
print("nota5: ", nota5)
print(70*"=")
print("media: {media:.2f}")
print("situação: ",resultado)