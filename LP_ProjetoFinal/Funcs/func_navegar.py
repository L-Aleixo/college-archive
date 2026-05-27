'''
TITLE: func_navegar
AUTHOR: Leonardo Aleixo
REVIWER: Leonardo Aleixo
TESTER: Leonardo Aleixo
'''
import os
#FUNÇÃO IMPORTANTÍSSIMA RESPONSÁVEL POR FAZER O PYTHON SABER TROCAR DE PASTA.
#SEM ISSO ELE SIMPLESMENTE NÃO SABE SUBIR O NÍVEL PARA ACESSAR OS LOGS!!
def navegar():
    direrorio = os.path.dirname(os.path.abspath(__file__))
    os.chdir(direrorio)