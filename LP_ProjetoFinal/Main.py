'''
TITLE: Main
AUTHOR: Leonardo Aleixo
REVIWER: Leonardo Aleixo e Célio Soares
TESTER: Leonardo Aleixo e Célio Soares
'''
#from Funcs.func_ import 
from Funcs.func_usuarios_ativos import usuarios_ativos
from Funcs.func_tipos_senhas import tipos_senhas
from Funcs.func_pico_e_vale import pico_e_vale
from Funcs.func_atividade_usuarios import atividade_usuarios
from Funcs.func_media_usuario import media_usuario
from Funcs.func_media_total import media_total
from Funcs.func_historiador import historiador
from Funcs.func_busca import busca
from Funcs.func_backup import backup

nome_arquivo = '../Logs/log.txt'
encerrar = False #variável de encerramento. Só se torna True através da função 'bye()' de saída.

def check(num): #FUNÇÃO -1: Analizar o resultado do seletor e retornar a exceção 'OverflowError' caso o valor não seja válido.
    if num < 0 or num > 9:
        raise OverflowError
    else:
        return num

def seletor (): #FUNÇÃO 0: Selecionar qual função será executada pelo programa.
    #Menu de seleção:
    print("--------------------------------------------------\nInforme qual função deseja executar:\n")
    print("0. Limpar o terminal.\n1. Quantidade de usuários ativos no sistema.\n2. Quantidade de senhas por tipo.\n3. Datas com mais e menos acessos.\n4. Usuários mais e menos ativos.\n5. Tempo médio de login por usuário.\n6. Tempo médio de login geral.\n7. Buscar no histórico.\n8. Fazer backup dos logs.\n9. Sair do programa.\n")

    while True: #Força um loop entre o try e as exceções até que o 'return' saia do while, quando nenhum 'except' for acionado.
        try:
            select = int(input("Digite uma das opções (0 até 9): "))
            select = check(select)
            return select
        except ValueError: #Emite uma mensagem caso o valor digitado não seja um número
            print("Utilize um número de 0 até 9 para selecionar.\n")
        except OverflowError: #Mensagem caso o valor numérico não esteja no intervalo.
            print("Utilize um número DE 0 até 9 para selecionar. \n")

def switch_case (val): #FUNÇÃO 0.5: Selecionar qual função será chamada.
    if val == 0:
        limpar()
    elif val == 1: #Coloca a descrição da tarefa em 'val' e envia tudo pra função que faz o histórico
        res = usuarios_ativos(nome_arquivo) 
        val = 'Usuários ativos'
        historiador(val, res)
    elif val == 2:
        res = tipos_senhas(nome_arquivo)
        val = 'Tipos de senhas'
        historiador(val, res)
    elif val == 3:
        res = pico_e_vale(nome_arquivo)
        val = 'Datas com mais e menos acessos'
        historiador(val, res)
    elif val == 4:
        res = atividade_usuarios(nome_arquivo)
        val = 'Usuários mais e menos ativos'
        historiador(val, res)
    elif val == 5:
        res = media_usuario(nome_arquivo)
        val = 'Média de tempo on-line de cada usuário'
        historiador(val, res)
    elif val == 6:
        res = media_total(nome_arquivo)
        val = 'Média de tempo on-line entre todos os usuários'
        historiador(val, res)
    elif val == 7:
        res = busca()
        val = 'Busca por data'
        historiador(val, res)
    elif val == 8:
        res = backup(nome_arquivo)
        val = 'Backups'
        historiador(val, res)
    else:
        bye()

def limpar(): #FUNÇÃO 0.75: Limpar o terminal
    import os
    os.system('cls||clear')

def bye (): #FUNÇÃO 7: Sair.
    print("[Fim da execução. Muito obrigado por usar nosso programa!]\n")
    global encerrar
    encerrar = True

def enter (): #FUNÇÃO 8: Continuar. Apenas tem a função de permitir que o usuário leia devidamente o resultado 
#de sua execução antes que o menu de seleção seja jogado na tela novamente.
    input("[Pressione ENTER para continuar]\n")

print("\n== PROJETO FINAL DE LINGUAGEM DE PROGRAMAÇÃO\n== Por Adrian, Célio, Leonardo, Pedro Rios e Vitor Emanuell - DC2") #Apresentação do grupo

while True: #Programa será executado repetidamente até que o usuário saia com a função 7 de encerrmento.
    f = seletor()
    print()
    switch_case(f)

    if encerrar: #Sai do programa caso a variável tenha sido alterada pela função 'bye()'
        break
    else:
        enter()