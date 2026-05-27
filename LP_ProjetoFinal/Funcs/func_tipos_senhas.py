'''
TITLE: func_tipo_senhas
AUTHOR: Célio Soares
REVIWER: Célio Soares e Leonardo Aleixo
TESTER: Célio Soares e Leonardo Aleixo
'''
from .func_navegar import navegar #IMPORTA A FUNÇÃO DE TROCAR DE PASTAS. SEM ISSO NÃO RODA!!

def tipos_senhas (nome_arquivo):
    navegar()
    try:
        nova_lista_senha = []
        lista_num = []
        lista_alfanum = []
        lista_alfa = []
        lista2=[]
        with open(nome_arquivo, 'r') as arq:
            for linha in arq.readlines():
                lista_lin = linha.strip().split(',') 
                if lista_lin[0] not in lista2:  # Verifica se o usuário da linha atual não está na lista2 (lista de usuários únicos). Se não estiver, o adiciona à lista e contabiliza sua senha. Se já estiver, o ignora.
                    lista2.append(lista_lin[0])
                    nova_lista_senha.append(lista_lin[1])
                tamanho_lista = len(nova_lista_senha)
            print('\n\nTotal de senhas encontradas no arquivo: ', tamanho_lista, '\n')
            
            for registro in nova_lista_senha:
                total_caracteres = len(registro)
                res = registro.count('1') + registro.count('2') + registro.count('3') + registro.count('4') + registro.count('5') + registro.count('6') + registro.count('7') + registro.count('8') + registro.count('9') + registro.count('0')# Conta quantos dígitos numéricos estão na senha.
                if res == total_caracteres: #Aqui verifica o tipo da senha, e as adiciona à lista correspondente.
                    lista_num.append(registro)
                    print(f'Tamanho: {total_caracteres}, Números: {res}, (numérica)')
                elif res == 0:
                    lista_alfa.append(registro)
                    print(f'Tamanho: {total_caracteres}, Números: {res}, (alfabética)')
                else:
                    lista_alfanum.append(registro)
                    print(f'Tamanho: {total_caracteres} Números: {res}, (alfanumérica)')
            
            n = len(lista_num) #Calcula o número de senhas de cada tipo.
            a = len(lista_alfa)
            an = len(lista_alfanum)
                    
            print(f'\n| Há {n} senhas do tipo exclusivamente númericas (formada só por números!)')
            print(f'| Há {a} senhas do tipo exclusivamente alfabéticas (formada só por letras!)')
            print(f'| Há {an} senhas do tipo alfanúmericas (formada pela combinação de números e/ou letras e/ou símbolos!)\n')

            resul = f"{tamanho_lista} senhas|{n} numéricas|{a} alfabéticas|{an} alfanuméricas"
            return resul

    except IOError:
        print(f"[Erro ao ler o arquivo: {nome_arquivo}]")
