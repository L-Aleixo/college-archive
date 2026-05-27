#
#LEONARDO ALEIXO MANHÃES - L.P.D.C. II
#

import random

#EXERCÍCIO 1
def exercicio1(vetor):
    for i in range(15):
        vetor.append(random.randint(1, 1000))
    for num in vetor:
        tipo = "Par" if num % 2 == 0 else "Ímpar"
        print(f"{num}  ({tipo})")

#EXERCÍCIO 2
def exercicio2(vetor):
    for i in range(30):
        vetor.append(random.randint(1, 1000))
    print("Múltiplos de 6:")
    for num in vetor:
        if num % 6 == 0:
            print(num)

#EXERCÍCIO 3
def exercicio3(vetor):
    for i in range(10):
        vetor.append(random.randint(1, 1000))
    vetor_invertido = vetor[::-1]
    print("Vetor original:", vetor)
    print("Vetor invertido:", vetor_invertido)

#EXERCÍCIO 4
def exercicio4(vetor1, vetor2):
    for i in range(10):
        vetor1.append(random.randint(1, 1000))
        vetor2.append(random.randint(1, 1000))
    vetor_intercalado = [None]*(len(vetor1)+len(vetor2))
    vetor_intercalado[::2] = vetor1
    vetor_intercalado[1::2] = vetor2
    print("Vetor 1:", vetor1)
    print("Vetor 2:", vetor2)
    print("Vetor Intercalado:", vetor_intercalado)

#EXERCÍCIO 5
def exercicio5(vetor1, vetor2, vetor3):
    vetor_resultado = []
    for i in range(5):
        if vetor3[i] == "+":
            resultado = vetor1[i] + vetor2[i]
        elif vetor3[i] == "-":
            resultado = vetor1[i] - vetor2[i]
        elif vetor3[i] == "*":
            resultado = vetor1[i] * vetor2[i]
        else:
            if vetor2[i] == 0:
                resultado = "∞"
            else:
                resultado = vetor1[i] / vetor2[i]
        vetor_resultado.append(resultado)
    print("Vetor 1:", vetor1)
    print("Vetor 2:", vetor2)
    print("Resultados das operações (+, -, *, /):")
    for result in vetor_resultado:
        print(result)

#EXERCÍCIO 6
def exercicio6():
    matriz = [[(i*10) + j for j in range(1, 6)] for i in range(1, 6)]
    for linha in matriz:
        print(linha)

#EXERCÍCIO 7
def exercicio7(string):
    print(string.upper())

#EXERCÍCIO 8
def exercicio8(string, caractere):
    contagem = string.count(caractere.upper()) + string.count(caractere.lower())
    print(f"O caractere '{caractere}' aparece {contagem} vezes na string.")

#EXERCÍCIO 9
def exercicio9(string, caractere):
    string_modificada = string.replace(caractere.upper(), "").replace(caractere.lower(), "")
    print(f"String após remoção do caractere '{caractere}': {string_modificada}")

##EXERCÍCIO 0
def menu():
    sair = False
    while not sair:
        print("\n===> LEONARDO ALEIXO MANHÃES - L.P.D.C. II \nMenu:")
        print("1. Par ou ímpar")
        print("2. Múltiplos de 6")
        print("3. Vetores inversos")
        print("4. Vetores intercalados")
        print("5. Calculadora confusa")
        print("6. Matriz de posições")
        print("7. CAPS LOCK")
        print("8. Contagem de caracteres")
        print("9. Exclusão de caracteres")
        print("0. Sair")
        
        opcao = int(input("\nEscolha uma opção: "))

        if opcao == 1:
            vetor = []
            exercicio1(vetor)
            input("\nExercício concluído. Aperte ENTER para continuar.")
        elif opcao == 2:
            vetor = []
            exercicio2(vetor)
            input("\nExercício concluído. Aperte ENTER para continuar.")
        elif opcao == 3:
            vetor = []
            exercicio3(vetor)
            input("\nExercício concluído. Aperte ENTER para continuar.")
        elif opcao == 4:
            vetor1, vetor2 = [], []
            exercicio4(vetor1, vetor2)
            input("\nExercício concluído. Aperte ENTER para continuar.")
        elif opcao == 5:
            vetor1 = [int(input(f"Digite o valor {i+1} do vetor 1: ")) for i in range(5)]
            vetor3 = []
            for i in range(5):
                operacao = str(input(f"Digite a operação desejada para o {i+1}º cálculo ( + - * / ): "))
                while operacao not in ["+", "-", "*", "/"]:
                    operacao = str(input(f"Operação inválida! Digite a operação desejada para o {i+1}º cálculo ( + - * / ): "))
                vetor3.append(operacao)
            vetor2 = [int(input(f"Digite o valor {i+1} do vetor 2: ")) for i in range(5)]
            exercicio5(vetor1, vetor2, vetor3)
            input("\nExercício concluído. Aperte ENTER para continuar.")

        elif opcao == 6:
            exercicio6()
            input("\nExercício concluído. Aperte ENTER para continuar.")

        elif opcao == 7:
            string = input("Digite uma string: ")
            exercicio7(string)
            input("\nExercício concluído. Aperte ENTER para continuar.")

        elif opcao == 8:
            string = input("Digite uma string: ")
            caractere = input("Digite um caractere: ")
            exercicio8(string, caractere)
            input("\nExercício concluído. Aperte ENTER para continuar.")

        elif opcao == 9:
            string = input("Digite uma string: ")
            caractere = input("Digite um caractere: ")
            exercicio9(string, caractere)
            input("\nExercício concluído. Aperte ENTER para continuar.")

        elif opcao == 0:
            print("Saindo...")
            sair = True
        else:
            print("Opção inválida. Tente novamente.")

# Programa Principal
if __name__ == "__main__":
    menu()
