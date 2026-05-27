'''
TITLE: func_busca
AUTHOR: Leonardo Aleixo
REVIWER: Leonardo Aleixo
TESTER: Leonardo Aleixo
'''
import os
from .func_navegar import navegar #IMPORTA A FUNÇÃO DE TROCAR DE PASTAS. SEM ISSO NÃO RODA!!
from datetime import datetime

encerrar = False
def check(num, i): #FUNÇÃO para analizar o resultado do seletor e retornar a exceção 'OverflowError' caso o valor não seja válido.
    if i == 0:
        if num < 1 or num > 9:
            raise OverflowError
        else:
            return num
    elif i == 1:
        if num < 1 or num > 31:
            raise OverflowError
        else:
            return num
    elif i == 2:
        if num < 1 or num > 12:
            raise OverflowError
        else:
            return num
    else:
        ano = int(datetime.now().strftime("%Y"))
        if num < 2023 or num > ano:
            raise OverflowError
        else:
            return num
        
def enter (): #FUNÇÃO Continuar. Apenas tem a função de permitir que o usuário leia devidamente o resultado 
#de sua execução antes que o menu de seleção seja jogado na tela novamente.
    input("[Pressione ENTER para continuar]\n")

def bye (): #FUNÇÃO 9: Sair.
    print("[Retornando ao menu principal.]\n")
    global encerrar
    encerrar = True

def switch_case(val):
    if val == 1: #Coloca a descrição da tarefa em 'val' 
        val = 'Usuários ativos'
    elif val == 2:
        val = 'Tipos de senhas'
    elif val == 3:
        val = 'Datas com mais e menos acessos'
    elif val == 4:
        val = 'Usuários mais e menos ativos'
    elif val == 5:
        val = 'Média de tempo on-line de cada usuário'
    elif val == 6:
        val = 'Média de tempo on-line entre todos os usuários'
    elif val == 7:
        val = 'Busca por data'
    elif val == 8:
        val = 'Backups'
    else:
        bye()
    return val

def menu (i):
    while True:
        try:
            select = int(input("| Digite uma das opções para busca (1 até 9): "))
            select = check(select, i)
            return select
        except ValueError: #Emite uma mensagem caso o valor digitado não seja um número
                print("| Utilize um número de 1 até 9 para selecionar. \n")
        except OverflowError: #Mensagem caso o valor numérico não esteja no intervalo.
                print("| Utilize um número DE 1 até 9 para selecionar. \n")

def busca ():
    navegar() #Função que faz os caminhos das pastas funcionarem.
    res = 0
    while True:
        print("--------------------------------------------------\nInforme qual dado do histórico deseja buscar:\n")
        print("1. Usuários ativos no sistema.\n2. Tipos de senhas.\n3. Atividade por data.\n4. Atividade dos usuários.\n5. Tempo médio de login por usuário.\n6. Tempo médio de login geral.\n7. Buscas no histórico.\n8. Backup dos logs.\n9. Cancelar.\n")
        i = 0
        select = menu(i)
        val = switch_case(select)
        if encerrar: #Sai do programa caso a variável tenha sido alterada pela função 'bye()'
            break
        i += 1
        while True:
            try:
                dia = int(input("| Informe o dia da busca (DD): "))
                dia = check(dia, i)
                break
            except:
                print("| Esse dia não existe.\n")

        i += 1
        while True:
            try:
                mes = int(input("| Informe o mês da busca (MM): "))
                mes = check(mes, i)
                break
            except:
                print("| Esse mês não existe.\n")
        
        i += 1
        while True:
            try:
                ano = int(input("| Informe o ano da busca (YYYY): "))
                ano = check(ano, i)
                break
            except:
                print("| Esse ano não está disponível.\n")

        data = f"{dia:02}/{mes:02}/{ano}"
        i = 1
        escrivinhadeira = f"{dia:02}-{mes:02}-{ano}_{val}.txt"
        escrivinhadeira = escrivinhadeira.replace(" ", "-")

        if os.path.exists("..\Logs\historico.txt"): #Checa se o arquivo de histórico já existe ou não.
                with open("..\Logs\historico.txt", 'r') as arq:
                    with open(f"..\Buscas\{escrivinhadeira}", 'w') as busc:
                        busc.write('RESULTADOS:\n\n')
                        for linha in arq.readlines():
                            lista_lin = linha.strip().split(',')
                            if lista_lin[0] == data and lista_lin[2] == val:
                                busc.write(f'{linha}')
                                res += 1
                    if res > 0:
                        print(f"[Fim da busca. Foram encontrados {res} resultados. Cheque a pasta de buscas!]")
                    else:
                        print(f"[Fim da busca. Nenhum resultado foi encontrado.]")
                    res = 0
                    enter()
        else:
            print(f"[Erro ao ler o arquivo historico.txt]")
    return res