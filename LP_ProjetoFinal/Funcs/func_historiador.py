import os
from .func_navegar import navegar #IMPORTA A FUNÇÃO DE TROCAR DE PASTAS. SEM ISSO NÃO RODA!!
from datetime import datetime

def historiador (cons, res):
    navegar()
    momentoCons = datetime.now().strftime("%d/%m/%Y,%H:%M") #pega a data e hora já no formato dd/mm/aa,hh:mm para facilitar manipulação depois

    if os.path.exists("..\Logs\historico.txt"): #Checa se o arquivo de histórico já existe ou não.
        abrir = 'a'
    else: #Se existir o arquivo é aberto como Append, senão ele cria um novo abrindo como Write
        abrir = 'w'

    with open("..\Logs\historico.txt", abrir) as arq: #Abre e escreve os resultados
        arq.write(f'{momentoCons},{cons},{res}\n') #data,hora,descrição,resultados separados por |
