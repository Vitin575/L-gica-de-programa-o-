#Atividade 1
n1 = float(input("Digite o primeiro valor: "))
n2 = float(input("Digite o segundo valor: "))
div = n1 / n2
print("O resultado da divisão é: ", div)

#Atividade 2
temp1 = int(input("Digite a temperatura: "))
cel = (temp1 - 32)/1.8
print("O valor convertido em celsius é: ", cel) 

#Atividade 3
dolar = float(input("digite um valor em dolares: "))
cotacao = 5
reais = dolar * cotacao
print("O valor em reais é: R$", reais)

#Atividade 4
print("Digite 3 numeros para calculara média aritmédicaentre eles")
num1 = int(input("Digite o primeiro numero: "))
num2 = int(input("Digite o segundo numero: "))
num3 = int(input("Digite o terceiro numero: "))
resultado = (num1 + num2 + num3)/3
print(f"A media aritimédica é: ", resultado)

#Atividade 5
nome = input("Digite seu nome: ")

print("O nome digitado foi: ", nome)
print("O tipo de dado armazenado é: ", type(nome))
#Atividade 6

numeros = [1,2,3,4,5,6,7,8,9,10]
dobro = [numero * 2 for numero in numeros]

print("Lista original: ", numeros)
print("Lista com o dobro: ", dobro)

#Atividade 7
num1 = int(input('Digite o primeiro número: '))
num2 = int(input('Digite o segundo número: '))
if num1 > num2:
    print("o maior número é: ", num1)
else:
    print("o maior número é: ", num2)

#Atividade 8
nome1 = input("Digite o nome do primeiro usuário:" )
sobrenome1 = input("Digite o sobrenome do primeiro usuario: ")

nome2 = input("Digite o nome do segundo usuário: ")
sobrenome2 = input("Digite o sobrenome do segundo usuário: ")
print("COmbinação 1: ", nome1, sobrenome2)
print("Combinação 2: ", nome2, sobrenome1)

#Atividade 9
numero = float(input("Digite um número: "))
metade = numero / 2
print("A metade do numero é: ", metade)

#Atividade 10
altura = float(input("Digite a altura do retangulo: "))
largura = float(input("Digite a largura do retangulo: "))
area = altura * largura
print("A área do retangulo é: ", area)

#atividade 11
num1 = int(input("me fale um numero e eu darei o antecessor e o sucessor: "))
ant = num1 - 1
suc = num2 + 1
print(f'O numero escolhido foi {num1}\n seu sucessor é: {suc}\n seu antecessor é: {ant}')
#desafio 12:

from math import sqrt
num1=int(input("Fale um número"))
print(f"O dobro desse número é: {num1*2}\n O triplo é:{num1*3}\n e a raiz quadrada dele é {sqrt(num1)}")

#desafio 13:
from math import sqrt
n1=int(input("Fale um número para calcular a raiz quadrada: "))
print(f"A raiz quadrada do número {n1} é {sqrt(n1)}")

#Desafio 14
num1=int(input("Fale um número: "))
num2=int(input("Fale outro número: "))
num3=int(input("Fale outro número: "))
mult=num1*num2*num3
print(f"O produto de todos eles juntos é {mult}")

#Desafio 15:
p1=float(input("Fale um número e eu vou aplicar o desconto de 10% nela: "))
print(f"O valor que você colocou foi {p1} e com o desconto ficou {p1*0.90}")

#Desafio16:
v1=int(input("Fale um valor:"))
t=int(input("Fale a taxa de juros: "))
i=int(input("Fale o tempo: "))
js=v1*t*i
print(f"O valor foi {v1}\nA taxa de juros foi de {t}\nE o juros simples foi {js} ")

#Atividade 17
horas = float(input("Digite a quantidade de horas:"))
minutos = horas * 60
print ("Minutos:", minutos)

#Atividade 18
m=float(input("Digite o valor em metros:"))
cm=m*100
mm=m*1000
km=m/1000
print("Centímetros:", cm)
print("milimetros:", mm)
print("quilometros:",km)

#Atividade 19
distancia = float(input("Digite a distancia percorrida:"))
c = int(input("Digite a quantidade do combustivel gasto:"))
m = (distancia+c)/2
print(f"O consumo medio do veiculo foi dito {m} ")
 
#atividade 20 
numero = int(input("Digite um numero: "))
print("O numero diigitado foi: ", numero)
if numero < 0:
    numero = -numero
    print("O valor absoluto do numero é: ", numero)
    