'''
TITLE: func_backup
AUTHOR: Leonardo Aleixo
REVIWER: Leonardo Aleixo
TESTER: Leonardo Aleixo
'''
import os
from .func_navegar import navegar
from datetime import datetime

def backup (nome_arquivo):
    navegar()
    dataBackup = datetime.now().strftime("%d_%m_%Y") #pega a data e hora já no formato DD_MM_AAAA para usar no nome dos backups
#===LOG:
    i = 1
    if os.path.exists(nome_arquivo): #Checa se o arquivo de histórico já existe ou não.
        try:
            with open(nome_arquivo, 'r') as arq:
                conteudoLog = arq.read()

            backupFile = f"{dataBackup}_log.txt"

            while os.path.exists(f"..\Backups\{backupFile}"):
                i += 1
                backupFile = f"{dataBackup}_log-{i}.txt"
            
            with open(f"..\Backups\{backupFile}", 'w') as arqB:
                arqB.write(conteudoLog)
            
            res = "True|"

        except IOError:
            print(f"[Erro ao ler o arquivo: {nome_arquivo}]")
            res = "False|"
    else:
        print(f"[Erro: arquivo {nome_arquivo} não existe!]")
        res = "False|"
#===HISTÓRICO:
    i = 1
    if os.path.exists("..\Logs\historico.txt"): #Checa se o arquivo de histórico já existe ou não.
        try:
            with open("..\Logs\historico.txt", 'r') as hist: #Abre e copia o histórico
                conteudoHist = hist.read()
            
            backupFile = f"{dataBackup}_historico.txt"

            while os.path.exists(f"..\Backups\{backupFile}"):
                i += 1
                backupFile = f"{dataBackup}_historico-{i}.txt"
            
            with open(f"..\Backups\{backupFile}", 'w') as histB:
                histB.write(conteudoHist)
            
            res += "True"

        except IOError:
            print("[Erro ao ler o arquivo: historico.txt]")
            res += "False"
    else:
        print("[Erro: O arquivo: 'historico.txt' não existe!]")
        res += "False"
    return res