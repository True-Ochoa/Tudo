numero_de_ciclistas = int(input())

nomes = []
dorsais = []
tempos_totais = []
pontos = []
pontos_montanha = []
camisola_amarela = ''
camisola_verde = ''
camisola_azul = ''

for i in range(numero_de_ciclistas):
    temp = input()
    nome, dorsal, tempo_total, ponto, pontosMontanha = temp.split(" ")
    tempo_total_h, tempo_total_m = tempo_total.split(":")
    tempo_total_h = int(tempo_total_h)
    tempo_total_m = int(tempo_total_m)
    tempo_total = tempo_total_h * 60 + tempo_total_m
    tempo_total = int(tempo_total)
    ponto = int(ponto)
    pontosMontanha = int(pontosMontanha)
    dorsal = int(dorsal)
    nomes.append(nome)
    dorsais.append(dorsal)
    tempos_totais.append(tempo_total)
    pontos.append(ponto)
    pontos_montanha.append(pontosMontanha)

min_before = '0'
dorsais_comp = []
amarelas_posiveis = []
tempos_totais_temp = tempos_totais[::]

for i in range(len(tempos_totais)):
    minimum = min(tempos_totais_temp)
    if minimum == min_before or min_before == '0':
        amarelas_posiveis.append(minimum)
        index = tempos_totais_temp.index(minimum)
        del tempos_totais_temp[index]
        min_before = minimum
        min_before = int(min_before)
    else:
        break

for i in range(len(amarelas_posiveis)):
    index = tempos_totais.index(amarelas_posiveis[i])
    dorsais_comp.append(dorsais[index])

min_dorsal = min(dorsais_comp)
min_dorsal_index = dorsais.index(min_dorsal)
nome_amarela = nomes[min_dorsal_index]
dorsal_amarela = dorsais[min_dorsal_index]
del tempos_totais[min_dorsal_index]

print(f'AMARELA', nome_amarela, dorsal_amarela)

max_before = '0'
verdes_possiveis = []
pontos_temp = pontos[::]

for i in range(len(pontos)):
    maximum = max(pontos_temp)
    if maximum == max_before or max_before == '0':
        verdes_possiveis.append(maximum)
        index = pontos_temp.index(maximum)
        del pontos_temp[index]
        max_before = maximum
        max_before = int(max_before)
    else:
        break

dorsais_comp_verde = []

for i in range(len(verdes_possiveis)):
    index = pontos.index(verdes_possiveis[i])
    dorsais_comp_verde.append(dorsais[index])

min_dorsal = min(dorsais_comp_verde)
min_dorsal_index = dorsais.index(min_dorsal)
nome_verde = nomes[min_dorsal_index]
dorsal_verde = dorsais[min_dorsal_index]
del pontos[min_dorsal_index]

print(f'VERDE', nome_verde, dorsal_verde)