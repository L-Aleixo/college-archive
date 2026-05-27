'''
TITLE: func_usuarios_ativos
AUTHOR: Leonardo Aleixo
REVIWER: Leonardo Aleixo 
TESTER: Leonardo Aleixo
'''
from .func_navegar import navegar #IMPORTA A FUNÇÃO DE TROCAR DE PASTAS. SEM ISSO NÃO RODA!!

def usuarios_ativos (nome_arquivo): #FUNÇÃO 1: Checar quantos usuários ativos existem no sistema.
    navegar()
    try:
        lista2=[]
        with open(nome_arquivo, "r") as arq:
            for linha in arq.readlines(): #Lendo cada lina e depois fazendo a divisão por ',' em vez de cada caractere para trabalharmos.
                lista = linha.split(",") #ESTAS DUAS LINHAS SÃO IMPORTANTES PARA TODAS AS FUNÇÕES DO MENU!

                if lista[0] not in lista2: #Checa se o user da linha atual já foi contabilizado ou não.
                    lista2.append(lista[0]) #Caso não, o adiciona à lista.
        
        print(f"| Foram encontrados <{len(lista2)}> usuários no log do sistema.\n")
        print(f"Confira relação de usuários a seguir:\n{str(lista2).strip('[]')}\n")

        return len(lista2)

    except IOError:
        print(f"[Erro ao ler o arquivo: {nome_arquivo}]")
