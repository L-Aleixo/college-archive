def conversor(minutos): #FUNÇÃO 6.5: Converte valores reais para valores de tempo.
    horas, minutos = divmod(minutos, 60) #Transforma os minutos em horas e minutos restantes.
    minutos, segundos = divmod(minutos, 60) #Transforma minutos em minutos e segundos.

    horas = int(horas)
    minutos = int(minutos)
    segundos = int(segundos)

    tempo_final = f'{horas:02}:{minutos:02}:{segundos:02}'
    return tempo_final