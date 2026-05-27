#
#LEONARDO ALEIXO MANHÃES - L.P.D.C. II
#

import random
import math

#EXERCÍCIO 1
def exercicio1(ano, marca, modelo, cor):
    class Carro:
        def __init__(self, marca, modelo, ano, cor, ligado = False, movimento = False, velocidade = 0):
            self.marca = marca
            self.modelo = modelo
            self.ano = ano
            self.cor = cor
            self.ligado = ligado
            self.movimento = movimento
            self.velocidade = velocidade

        def ligar(self):
            if self.ligado:
                print(f'O {self.marca} {self.modelo} já está ligado!')
                return
            print(f'O {self.marca} {self.modelo} foi ligado.')
            self.ligado = True
        
        def desligar(self):
            if not self.ligado:
                print(f'O {self.marca} {self.modelo} não está ligado!')
                return
            print(f'O {self.marca} {self.modelo} foi desligado.')
            self.ligado = False
            if self.movimento:
                print(f'O {self.marca} {self.modelo} perdeu o controle e bateu ao ser desligado em movimento :)')
                self.movimento = False
                self.velocidade = 0
        
        def acelerar(self):
            if not self.ligado:
                print(f'O {self.marca} {self.modelo} deve estar ligado!')
                return
            if not self.movimento:
                print(f'O {self.marca} {self.modelo} começou a se movimentar.')
                self.movimento = True
            self.velocidade += 30
            print(f'O {self.marca} {self.modelo} está se movimentando a {self.velocidade}km/h')

        def desacelerar(self):
            if not self.movimento:
                print(f'O {self.marca} {self.modelo} está parado.')
                return
            self.velocidade -= 30
            if not self.velocidade:
                self.movimento = False
                print(f'O {self.marca} {self.modelo} parou.')
                return
            print(f'O {self.marca} {self.modelo} está se movimentando a {self.velocidade}km/h')

        def frear(self):
            if not self.movimento:
                print(f'O {self.marca} {self.modelo} está parado.')
            elif self.velocidade <= 60:
                print(f'O {self.marca} {self.modelo} parou.')
            elif self.velocidade <= 120:
                print(f'O {self.marca} {self.modelo} parou bruscamente.')
            elif self.velocidade <= 210:
                print(f'A {self.velocidade}km/h, o {self.marca} {self.modelo} deu um cavalo de pau e parou.')
            else:
                print(f'A {self.velocidade}km/h, o {self.marca} {self.modelo} tentou frear e capotou. Parabéns.')
            self.movimento = False
            self.velocidade = 0
        
        def menu(self):
            sair = False
            while not sair:
                print(f"\nMENU DO VEÍCULO - {self.marca} {self.modelo} {self.ano}")
                print("1. Ligar")
                print("2. Acelerar 30km/h")
                print("3. Desacelerar 30km/h")
                print("4. Frear")
                print("5. Desligar")
                print("0. Sair")

                opcao = int(input("\nEscolha o que fazer: "))

                if opcao == 1:
                    self.ligar()
                    input('\nPressione ENTER para prosseguir ao menu.')
                elif opcao == 2:
                    self.acelerar()
                    input('\nPressione ENTER para prosseguir ao menu.')
                elif opcao == 3:
                    self.desacelerar()
                    input('\nPressione ENTER para prosseguir ao menu.')
                elif opcao == 4:
                    self.frear()
                    input('\nPressione ENTER para prosseguir ao menu.')
                elif opcao == 5:
                    self.desligar()
                    input('\nPressione ENTER para prosseguir ao menu.')
                elif opcao == 0:
                    if self.ligado:
                        print(f'O {self.marca} {self.modelo} deve estar desligado!')
                    print("Saindo...")
                    sair = True
                else:
                    print("Opção inválida. Tente novamente.")


    veiculo = Carro(marca, modelo, ano, cor)
    veiculo.menu()

#EXERCÍCIO 2
def exercicio2(ano, nome, profissao):
    class Pessoa:
        def __init__(self, nome, ano, profissao, bissexto = False):
            self.nome = nome
            self.ano = ano
            self.profissao = profissao
            self.bissexto = bissexto
        
        def bis(self):
            print()
            if self.ano % 4 == 0 and self.ano % 100 != 0:
                self.bissexto = True
                print(f"{self.nome} nasceu num ano bissexto!")
            elif self.ano % 400 == 0:
                self.bissexto = True
                print(f"{self.nome} nasceu num ano bissexto!")
            else:
                print(f"{self.nome} NÃO nasceu num ano bissexto!")

    individuo = Pessoa(nome, ano, profissao)
    individuo.bis()

#EXERCÍCIO 3
def exercicio3(altura, largura):
    class Retangulo:
        def __init__(self, altura, largura, perimetro = 0, area = 0):
            self.altura = altura
            self.largura = largura
            self.perimetro = perimetro
            self.area = area
    
        def calc(self):
            self.perimetro = (self.largura * 2) + (self.altura * 2)
            self.area = self.altura * self.largura
            print(f"\nRetângulo {self.altura}x{self.largura}:")
            print(f"Perímetro = {self.perimetro} \nÁrea = {self.area}")
    
    retan = Retangulo(largura, altura)
    retan.calc()

#EXERCÍCIO 4
def exercicio4(raio):
    class Circulo:
        def __init__(self, raio, circun, area):
            self.raio = raio
            self.circun = circun
            self.area = area
        
        def calc(self):
            self.circun = 2 * math.pi * self.raio
            self.area = math.pi * (self.raio * self.raio)
            print(f"\nCírculo raio {self.raio}:")
            print(f"Diametro = {self.raio * 2} \nCircunferência = {self.circun} \nÁrea = {self.area}")
        
    circulo = Circulo(raio)
    circulo.calc()

#EXERCÍCIO 5
def exercicio5(horas, minutos, segundos):
    class Segundos:
        def __init__(self, horas, minutos, segundos):
            self.horas = horas
            self.minutos = minutos
            self.segundos = segundos
        
        def segstotais(self):
            print(f"\nTempo decorrido: \n| {self.horas} horas, {self.minutos} minutos, e {self.segundos} segundos")
            self.minutos += self.horas * 60
            self.segundos += self.minutos * 60
            print(f"\nTempo total em segundos: \n| {self.segundos} segundos")
    
    tempo = Segundos(horas, minutos, segundos)
    tempo.segstotais()

#EXERCÍCIO 6
def exercicio6(escolha, user):
    class Jogo:
        def __init__(self, escolha, user, sys=0):
            self.escolha = escolha
            self.user = user
            self.sys = sys

        def gameplay(self):
            self.sys = random.randint(0,5)
            print(f"O sistema jogará com o número {self.sys}")

            result = (self.user + self.sys) % 2

            if result == 0:
                print("\nO resultado foi Par.")
                if self.escolha.upper() == "P":
                    print("O usuário ganhou!")
                else:
                    print("O sistema ganhou!")
            else:
                print("\nO resultado foi Ímpar.")
                if self.escolha.upper() == "I":
                    print("O usuário ganhou!")
                else:
                    print("O sistema ganhou!")
    
    jogo = Jogo(escolha, user)
    jogo.gameplay()

#EXERCÍCIO 7
def exercicio7(titulo, autor, ano, editora):
    class Livro:
        def __init__(self, titulo, autor, ano, editora, disponivel = True):
            self.titulo = titulo
            self.autor = autor
            self.ano = ano
            self.editora = editora
            self.disponivel = disponivel

        def alugar(self):
            if not self.disponivel:
                print(f'O livro {self.titulo} está indisponível.')
                return
            print(f'Você alugou o livro {self.titulo}.')
            self.disponivel = False
        
        def devolver(self):
            if self.disponivel:
                print(f'O livro {self.titulo} já foi devolvido.')
                return
            print(f'Você devolveu o livro {self.titulo}.')
            self.disponivel = True

        def dados(self):
            print(f"\nTítulo: \n| {self.titulo}")
            print(f"Autor(a): \n| {self.autor}")
            print(f"Editora: \n| {self.editora}")
            print(f"Ano de publicação: \n| {self.ano}")
            print(f"Status:")
            if self.disponivel:
                print("| Disponível")
            else:
                print("| Indisponível")
        
        def menu(self):
            sair = False
            while not sair:
                print(f"\n===MENU DA BIBLIOTECA===")
                print("1. Alugar")
                print("2. Devolver")
                print("3. Checar dados")
                print("0. Sair")

                opcao = int(input("\nEscolha o que fazer: "))

                if opcao == 1:
                    self.alugar()
                    input('\nPressione ENTER para prosseguir ao menu.')
                elif opcao == 2:
                    self.devolver()
                    input('\nPressione ENTER para prosseguir ao menu.')
                elif opcao == 3:
                    self.dados()
                    input('\nPressione ENTER para prosseguir ao menu.')
                elif opcao == 0:
                    print("Saindo...")
                    sair = True
                else:
                    print("Opção inválida. Tente novamente.")


    livro = Livro(titulo, autor, ano, editora)
    livro.menu()

##EXERCÍCIO 0
def menu():
    sair = False
    while not sair:
        print("\n\n\n\n===> LEONARDO ALEIXO MANHÃES - L.P.D.C. II \nMenu:")
        print("1. Carro")
        print("2. Nascimento Bissexto")
        print("3. Retângulo")
        print("4. Círculo")
        print("5. Segundos")
        print("6. Par ou Ímpar")
        print("7. Livro")
        print("0. Sair")
        
        opcao = int(input("\nEscolha uma opção: "))

        if opcao == 1:
            ano = 0
            marca = input('Informe a marca do carro: ')
            modelo = input('Informe o modelo do carro: ')
            while ano <= 1886 or ano > 2025:
                ano = int(input('Informe o ano do carro: '))
            cor = input('Informe a cor do carro: ')
            exercicio1(ano, marca, modelo, cor)
            input("\nExercício concluído. Aperte ENTER para continuar.")

        elif opcao == 2:
            ano = 0
            nome = input('\nInforme o nome: ')
            while ano <= 0 or ano > 2024:
                ano = int(input('Informe o ano de nascimento: '))
            profissao = input('Informe a profissão: ')
            exercicio2(ano, nome, profissao)
            input("\nExercício concluído. Aperte ENTER para continuar.")

        elif opcao == 3:
            largura = altura = 0
            while largura <= 0:
                largura = float(input("\nInforme um valor maior que zero para a LARGURA do retângulo: "))
            while altura <= 0:
                altura = float(input("\nInforme um valor maior que zero para a ALTURA do retângulo: "))
            exercicio3(altura, largura)
            input("\nExercício concluído. Aperte ENTER para continuar.")

        elif opcao == 4:
            raio = 0
            while raio <= 0:
                float(input("\nInforme um valor maior que zero para o RAIO do círculo: "))
            exercicio4(raio)
            input("\nExercício concluído. Aperte ENTER para continuar.")

        elif opcao == 5:
            horas = minutos = segundos = -1
            while horas < 0:
                horas = int(input("\nInforme um valor positivo para as HORAS: "))
            while minutos < 0:
                minutos = int(input("\nInforme um valor positivo para os MINUTOS: "))
            while segundos < 0:
                segundos = int(input("\nInforme um valor positivo para os SEGUNDOS: "))
            exercicio5(horas, minutos, segundos)
            input("\nExercício concluído. Aperte ENTER para continuar.")

        elif opcao == 6:
            escolha = "g"
            while escolha.upper() != "P" and escolha.upper() != "I":
                escolha = input("\nEscolha par ou ímpar (P/I): ")
            user = -1
            while user < 0:
                user = int(input("\nInforme o valor positivo que deseja jogar: "))
            exercicio6(escolha, user)
            input("\nExercício concluído. Aperte ENTER para continuar.")

        elif opcao == 7:
            ano = 4004
            titulo = input('Informe o título do livro: ')
            autor = input('Informe o autor(a) do livro: ')
            while ano > 2025:
                ano = int(input('Informe o ano de publicação do livro: '))
            editora = input('Informe a editora: ')
            exercicio7(titulo, autor, ano, editora)
            input("\nExercício concluído. Aperte ENTER para continuar.")

        elif opcao == 0:
            print("Saindo...")
            sair = True
        else:
            print("Opção inválida. Tente novamente.")

# Programa Principal
if __name__ == "__main__":
    menu()