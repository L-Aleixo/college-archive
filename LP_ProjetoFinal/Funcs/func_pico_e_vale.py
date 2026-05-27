'''
TITLE: func_pico_e_vale
AUTHOR: Vitor Emanuel e Leonardo Aleixo
REVIWER: Leonardo Aleixo
TESTER: Leonardo Aleixo e Célio Soares
'''
from .func_navegar import navegar #IMPORTA A FUNÇÃO DE TROCAR DE PASTAS. SEM ISSO NÃO RODA!!

def pico_e_vale (nome_arquivo): #FUNÇÃO 3: Checar quais dias foram o pico e o vale de acesso.
    navegar()
    try:
        lista_dias = []
        with open (nome_arquivo, 'r') as arq:
            for linha in arq.readlines():
                partes = linha.strip().split(',')
                data_login = partes[2] #Extrai a data de login da linha.
                dia = int(data_login.split('-')[2]) #Extrai o dia da data de login.
                lista_dias.append(dia)

        acessos_diarios = {} #Cria um dicionário para rastrear os acessos diários.
        for dia in lista_dias:
            if dia in acessos_diarios: #Contabiliza quantas vezes cada dia aparece no log,
                acessos_diarios[dia] += 1 
            else:
                acessos_diarios[dia] = 1 #Inicia a contagem de acessos em um dia, caso
        
        max = [lista_dias[0]] #Iniciando as listas que receberão o ou os dias com pico ou vale no acesso.
        min = [lista_dias[0]]
        quantMax = acessos_diarios[lista_dias[0]]
        quantMin = acessos_diarios[lista_dias[0]]

        for dia in range(1, len(lista_dias)):
            if acessos_diarios[lista_dias[dia]] > acessos_diarios[max[0]]:
                max = [lista_dias[dia]] #Define um novo limite caso o anterior seja superado.
                quantMax = acessos_diarios[lista_dias[dia]] #Contabiliza o novo limite.
            elif acessos_diarios[lista_dias[dia]] == acessos_diarios[max[0]]:
                if lista_dias[dia] not in max: #Adiciona dias que tenham a mesma quantidade de acesso à lista do limite, caso já não estejam.
                    max.append(lista_dias[dia])
            
            if acessos_diarios[lista_dias[dia]] < acessos_diarios[min[0]]:
                min = [lista_dias[dia]] #Leia o if anterior.
                quantMin = acessos_diarios[lista_dias[dia]]
            elif acessos_diarios[lista_dias[dia]] == acessos_diarios[min[0]]:
                if lista_dias[dia] not in min:
                    min.append(lista_dias[dia]) 

        for dia, acessos in acessos_diarios.items():
            if acessos != 1:
                print(f'O programa encontrou {acessos} acessos no dia {dia}')
            else:
                print(f'O programa encontrou apenas {acessos} acesso no dia {dia}')

        min_str = ', '.join(map(str, min)) #Transforma as listas em strings.
        max_str = ', '.join(map(str, max))

        print()

        if min == max:
            print("| Todos os dias analizados tiveram a mesma quantidade de acessos.\n")
        else: 
            if len(min) == 1:
                print(f"| O dia {min_str} obteve {quantMin} acessos, sendo o menor número de acessos dentre os dias analizados.")
            if len(min) > 1:
                print(f"| Os dias {min_str} obtiveram juntos {quantMin} acessos, sendo o menor número de acessos dentre os dias analizados.")
            if len(max) == 1:
                print(f"| O dia {max_str} obteve {quantMax} acessos, sendo o maior número de acessos dentre os dias analizados.")
            if len(max) > 1:
                print(f"| Os dias {max_str} obtiveram {quantMax} acessos, sendo o maior número de acessos dentre os dias analizados.")
        res = f"{min_str}:{quantMin}|{max_str}:{quantMax}".replace(', ','-') #MinDia:quantidade|MaxDia:quantidade
        print()
        return res
    except IOError:
        print(f"[Erro ao ler o arquivo: {nome_arquivo}]")