'''
TITLE: func_media_usuario
AUTHOR: Pedro Henrique e Leonardo Aleixo
REVIWER: Leonardo Aleixo
TESTER: Leonardo Aleixo
'''
from .func_navegar import navegar #IMPORTA A FUNÇÃO DE TROCAR DE PASTAS. SEM ISSO NÃO RODA!!

def media_usuario (nome_arquivo): #FUNÇÃO 5: Checar a média de tempo online de cada usuário.
    navegar()
    usuarios = {}
    res = []
    try:
        with open(nome_arquivo, "r") as arq:
            for linha in arq.readlines():
                lista_AA = linha.strip().split(',')
                nome_usuario = lista_AA[0]

                #Extrai as horas de entrada e saída e converte para segundos:
                horas_entrada = list(map(int, ",".join(lista_AA[3:4]).split(':')))
                horas_saida = list(map(int, ",".join(lista_AA[4:5]).split(':')))
                tempoE = (horas_entrada[0] * 3600) + (horas_entrada[1] * 60) + horas_entrada[2]
                tempoS = (horas_saida[0] * 3600) + (horas_saida[1] * 60) + horas_saida[2]

                media_diaria = tempoS - tempoE #Calcula o tempo de login diário.

                if nome_usuario in usuarios:  #Verifica se o usuário já existe no dicionário e adiciona o tempo de login.
                    usuarios[nome_usuario].append(media_diaria)
                else:
                    usuarios[nome_usuario] = [media_diaria]
        
        for chave, tempos in usuarios.items(): #Converte tudo de volta para o formato de horário padrão, e mostra o resultado.
            media_final = sum(tempos) // len(tempos)
            horas_final = media_final // 3600
            minutos_final = (media_final % 3600) // 60
            segundos_final = (media_final % 3600) % 60
            print(f'| {chave} passou em média {horas_final:02} horas, {minutos_final:02} minutos, e {segundos_final:02} segundos logado(a) durante todo o período analisado.\n')
            res.append(f"{chave}:{horas_final:02}:{minutos_final:02}:{segundos_final:02}")
        print()
        res = str(res).replace("[","").replace("]","").replace("'","").replace(", ","|")
        return res

    except IOError:
        print(f"[Erro ao ler o arquivo: {nome_arquivo}]")