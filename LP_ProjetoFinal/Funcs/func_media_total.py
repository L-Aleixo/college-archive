'''
TITLE: func_media_total
AUTHOR: Pedro Henrique e Leonardo Aleixo
REVIWER: Leonardo Aleixo
TESTER: Leonardo Aleixo
'''
from .func_navegar import navegar #IMPORTA A FUNÇÃO DE TROCAR DE PASTAS. SEM ISSO NÃO RODA!!
from .func_conversor import conversor
from datetime import datetime as dt #Importa o módulo 'datetime' como 'dt'.

def media_total (nome_arquivo): #FUNÇÃO 6: Checar a média de dempo de todos os usuários.
    navegar()
    try:
        total_horas_logadas = 0
        total_logs = 0

        with open(nome_arquivo, 'r') as arq:
            for linha in arq.readlines():
                lista_lin = linha.strip().split(',')

                #Divide as datas e horas:
                data_login = lista_lin[2].split('-')
                hora_entrada = lista_lin[3].split(':')
                hora_saida = lista_lin[4].split(':')

                dia = int(data_login[2])
                mes = int(data_login[1])
                ano = int(data_login[0])

                entrada_hora = int(hora_entrada[0])
                entrada_minuto = int(hora_entrada[1])
                entrada_segundo = int(hora_entrada[2])

                saida_hora = int(hora_saida[0])
                saida_minuto = int(hora_saida[1])
                saida_segundo = int(hora_saida[2])

                log_entrada = dt(ano, mes, dia, entrada_hora, entrada_minuto, entrada_segundo) #Cria o objeto data e hora de entrada
                log_saida = dt(ano, mes, dia, saida_hora, saida_minuto, saida_segundo) #Cria o objeto data e hora de saída
                tempo_logado = (log_saida - log_entrada)

                total_horas_logadas += tempo_logado.total_seconds() / 60 #Converte o total de horas para minutos.
                total_logs += 1

        media_tempo_logado = total_horas_logadas / total_logs
        media_tempo_final = conversor(media_tempo_logado) #Chama o conversor para formatar a saída de dados.
        resposta = media_tempo_final.split(':')
        print(f'| A média de tempo de uso do sistema dentre todos os usuários foi de: {resposta[0]} horas, {resposta[1]} minutos e {resposta[2]} segundos.\n')
        return media_tempo_final
                            
    except IOError:
        print(f"[Erro ao ler o arquivo: {nome_arquivo}]")