'''
TITLE: func_atividade_usuarios
AUTHOR: Adrian Lucas
REVIWER: Adrian Lucas e Leonardo Aleixo
TESTER: Adrian Lucas e Leonardo Aleixo
'''
from .func_navegar import navegar #IMPORTA A FUNÇÃO DE TROCAR DE PASTAS. SEM ISSO NÃO RODA!!

def atividade_usuarios (nome_arquivo): #FUNÇÃO 4: Vê quais usuários tiveram mais ou menos atividade no período analizado
    navegar()
    try: 
        contagem_de_logins = {} #cria um dicionario que é utilizado pra adicionar quantos logins foram feitos
        with open(nome_arquivo, 'r') as arq:
            for linha in arq.readlines():
                ind = linha.strip().split(',') #separa os usuarios, que foram definidos previamente sendo separados por virgula
                usuario = ind[0] #cada usuario é definido pelo indice '0' de cada linha
                if usuario in contagem_de_logins:
                    contagem_de_logins[usuario] += 1 #faz a leitura do arquivo para saber quantos logins existem
                else:
                    contagem_de_logins[usuario] = 1
            print('Quantidade de logins de cada usuário:\n', contagem_de_logins) #mostra a quantidade de logins de cada usuario
            #Diferente da lista,no  dicionario cada usuario tem um valor associado, Neste caso, estamos usando a função get do dicionário
            #para acessar os valores associados às chaves (usuários) e, em seguida, encontrar o usuário com o maior e o menor número de logins
            #com base nesses valores. Se utilizassemos o programa sem as duas funçoões, ele ia nos daria valores maximos em relação ao usuario 
            #e encontrariamos os valores de min como 'user1' e de max como 'user10'

            max_login = max(contagem_de_logins.values())
            min_login = min(contagem_de_logins.values())

            #Cria listas para armazenar os usuários com valores máximos e mínimos de logins
            usuarios_maximos = [user for user, login in contagem_de_logins.items() if login == max_login]
            usuarios_minimos = [user for user, login in contagem_de_logins.items() if login == min_login]

            min_str = ', '.join(map(str, usuarios_minimos))
            max_str = ', '.join(map(str, usuarios_maximos))

            if len(set(contagem_de_logins.values())) == 1:
                print('\n| Todos os usuários têm o mesmo número de logins.\n')
            else:
                if len(usuarios_minimos) > 1:
                    print(f'\n| Os usuários com menos entradas no sistema são: {min_str}')
                    print(f'| E esses usuários acessaram o sistema {min_login} vezes.')
                else:
                    print(f'\n| O usuário com menos entradas no sistema é: {min_str}')
                    print(f'| E esse usuário acessou o sistema {min_login} vezes.')
                
                if len(usuarios_maximos) > 1:
                    print(f'\n| Os usuários com mais entradas no sistema são: {max_str}')
                    print(f'| E esses usuários acessaram o sistema {max_login} vezes.\n')
                else:
                    print(f'\n| O usuário com mais entradas no sistema é: {max_str}')
                    print(f'| E esse usuário acessou o sistema {max_login} vezes.\n')
            res = f"{min_str}:{min_login}|{max_str}:{max_login}".replace(', ','-') #MinUsuário:quantidade|MaxUsuário:quantidade
            return res
    except IOError:
        print(f"[Erro ao ler o arquivo: {nome_arquivo}]")