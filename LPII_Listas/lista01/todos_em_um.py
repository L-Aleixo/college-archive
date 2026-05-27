print("\n-----------------------------------------------------")
print("\n> Defesa Cibernética IV - Fatec Jundiaí\n> LPII - Lista 1\n> LEONARDO ALEIXO MANHÃES")
input("> Todos os exercícios da lista serão executados em ordem um após o outro.\n[Aperte ENTER para iniciar]\n")

#==>EXERCÍCIO 1
print("\nExercício 1:\n")

while True:
    print("1 - Clientes")
    print("2 - Fornecedores")
    print("3 - Faturas")
    print("0 - SAIR")
    
    opcao = int(input("Escolha uma opção: "))
    
    if opcao == 0:
        break
    elif 1 <= opcao <= 3:
        print(f"Você escolheu a opção {opcao}")
    else:
        print("Opção inválida!")

input("\n=== Aperte ENTER para continuar ===\n")

#----------------------------------------------------------------------------------------------------------------------
#==>EXERCÍCIO 2
print("\nExercício 2:\n")

cotacao = float(input("Digite a cotação do dólar: "))
valor_dolares = float(input("Digite o valor em dólares: "))
valor_reais = cotacao * valor_dolares
print(f"O valor em reais é: R$ {valor_reais:.2f}")

input("\n=== Aperte ENTER para continuar ===\n")

#----------------------------------------------------------------------------------------------------------------------
#==>EXERCÍCIO 3
print("\nExercício 3:\n")

litros = float(input("Digite a quantidade de litros abastecidos: "))
km_percorridos = float(input("Digite a quantidade de quilômetros percorridos: "))

if litros > 0:
    consumo = km_percorridos / litros
    print(f"O consumo médio foi de {consumo} km/l")
else:
    print("A quantidade de litros deve ser maior que zero.")

input("\n ===Aperte ENTER para continuar ===\n")

#----------------------------------------------------------------------------------------------------------------------
#==>EXERCÍCIO 4
print("\nExercício 4:\n")

nota_trabalho = float(input("Digite a nota do trabalho: "))
nota_prova = float(input("Digite a nota da prova: "))

media = (nota_trabalho * 4 + nota_prova * 6) / 10
print(f"A média final é: {media:.1f}")

input("\n ===Aperte ENTER para continuar ===\n")

#----------------------------------------------------------------------------------------------------------------------
#==>EXERCÍCIO 5
print("\nExercício 5:\n")

celsius = float(input("Digite a temperatura em Celsius: "))
fahrenheit = (9/5) * celsius + 32
print(f"A temperatura em Fahrenheit é: {fahrenheit:.1f}°F")

input("\n ===Aperte ENTER para continuar ===\n")

#----------------------------------------------------------------------------------------------------------------------
#==>EXERCÍCIO 6
print("\nExercício 6:\n")

segundos = int(input("Digite o número de segundos: "))

horas = segundos // 3600
segundos %= 3600
minutos = segundos // 60
segundos %= 60

print(f"Horas: {horas}")
print(f"Minutos: {minutos}")
print(f"Segundos: {segundos}")

input("\n ===Aperte ENTER para continuar ===\n")

#----------------------------------------------------------------------------------------------------------------------
#==>EXERCÍCIO 7
print("\nExercício 7:\n")

dividendo = int(input("Digite o dividendo: "))
divisor = int(input("Digite o divisor: "))

if divisor != 0:
    quociente = dividendo // divisor
    resto = dividendo % divisor
    print(f"Quociente: {quociente}")
    print(f"Resto: {resto}")
else:
    print("Não é possível dividir por zero.")

input("\n ===Aperte ENTER para continuar ===\n")

#----------------------------------------------------------------------------------------------------------------------
#==>EXERCÍCIO 8
print("\nExercício 8:\n")

lado = float(input("Digite o lado do quadrado: "))

perimetro = 4 * lado
area = lado * lado
diagonal = lado * 2**0.5  # Usando a raiz quadrada de 2

print(f"Perímetro: {perimetro:.2f}")
print(f"Área: {area:.2f}")
print(f"Diagonal: {diagonal:.2f}")

input("\n ===Aperte ENTER para continuar ===\n")

#----------------------------------------------------------------------------------------------------------------------
#==>EXERCÍCIO 9
print("\nExercício 9:\n")

valor = float(input("Digite o valor: "))
desconto = float(input("Digite o percentual de desconto: "))

valor_desconto = valor * (desconto / 100)
novo_valor = valor - valor_desconto

print(f"O novo valor com desconto é: {novo_valor:.2f}")

input("\n ===Aperte ENTER para continuar ===\n")

#----------------------------------------------------------------------------------------------------------------------
#==>EXERCÍCIO 10
print("\nExercício 10:\n")

import math

raio = float(input("Digite o raio do círculo: "))

if raio > 0:
    area = math.pi * raio**2
    print(f"A área do círculo é: {area:.2f}")
else:
    print("O raio deve ser um número positivo.")
    
input("\n ===Aperte ENTER para continuar ===\n")

#----------------------------------------------------------------------------------------------------------------------
#==>EXERCÍCIO 11
print("\nExercício 11:\n")

numero = int(input("Digite um número: "))

if numero % 2 == 0:
    print("O número é par.")
else:
    print("O número é ímpar.")
    
input("\n ===Aperte ENTER para continuar ===\n")

#----------------------------------------------------------------------------------------------------------------------
#==>EXERCÍCIO 12
print("\nExercício 12:\n")

numero = int(input("Digite um número: "))

if numero == 0:
    print("O número é nulo.")
elif numero < 0:
    print("O número é negativo.")
else:
    print("O número é positivo.")
    
input("\n ===Aperte ENTER para continuar ===\n")

#----------------------------------------------------------------------------------------------------------------------
#==>EXERCÍCIO 13
print("\nExercício 13:\n")

num1 = float(input("Digite o primeiro número: "))
num2 = float(input("Digite o segundo número: "))
num3 = float(input("Digite o terceiro número: "))

maior = num1

if num2 > maior:
    maior = num2
if num3 > maior:
    maior = num3

print(f"O maior número é: {maior}")

input("\n ===Aperte ENTER para continuar ===\n")

#----------------------------------------------------------------------------------------------------------------------
#==>EXERCÍCIO 14
print("\nExercício 14:\n")

n1 = float(input("Digite a primeira nota: "))
n2 = float(input("Digite a segunda nota: "))
n3 = float(input("Digite a terceira nota: "))
n4 = float(input("Digite a quarta nota: "))

media = (n1 * 2 + n2 * 3 + n3 * 4 + n4) / 10

if media >= 7:
    print("Aluno aprovado.")
elif media < 5:
    print("Aluno reprovado.")
else:
    exame = float(input("Digite a nota do exame: "))
    media_final = (media + exame) / 2
    if media_final >= 5:
        print("Aluno aprovado na recuperação.")
    else:
        print("Aluno reprovado.")
        
input("\n ===Aperte ENTER para continuar ===\n")

#----------------------------------------------------------------------------------------------------------------------
#==>EXERCÍCIO 15
print("\nExercício 15:\n")

num1 = float(input("Digite o primeiro número: "))
num2 = float(input("Digite o segundo número: "))

if num1 == num2:
    print("Os números são iguais.")
else:
    print("Os números são diferentes.")
    if num1 > num2:
        print(f"{num1} é o maior.")
    else:
        print(f"{num2} é o maior.")

input("\n ===Aperte ENTER para continuar ===\n")

#----------------------------------------------------------------------------------------------------------------------
#==>EXERCÍCIO 16
print("\nExercício 16:\n")

idade = int(input("Digite a idade do atleta: "))

if 5 <= idade <= 10:
    print("Categoria: Infantil")
elif 11 <= idade <= 15:
    print("Categoria: Juvenil")
elif 16 <= idade <= 20:
    print("Categoria: Junior")
elif 21 <= idade <= 25:
    print("Categoria: Profissional")
else:
    print("Idade fora da faixa etária permitida.")
    
input("\n ===Aperte ENTER para continuar ===\n")

#----------------------------------------------------------------------------------------------------------------------
#==>EXERCÍCIO 17
print("\nExercício 17:\n")

nota = int(input("Digite a nota do aluno: "))

if nota < 3:
    conceito = "E"
elif 3 <= nota <= 5:
    conceito = "D"
elif 6 <= nota <= 7:
    conceito = "C"
elif 8 <= nota <= 9:
    conceito = "B"
else:
    conceito = "A"

print(f"O conceito do aluno é: {conceito}")