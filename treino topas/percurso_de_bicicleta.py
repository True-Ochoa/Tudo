nome_1 = input()
nome_2 = input()

tempos_inicio = input()
tempos_inicio = tempos_inicio.split(" ")

tempos_inicio = list(map(int, tempos_inicio))

tempo_inicio_1 = tempos_inicio[0] * 60 + tempos_inicio[1]
tempo_inicio_2 = tempos_inicio[2] * 60 + tempos_inicio[3]
diferença_inicio = tempo_inicio_1 - tempo_inicio_2

tempo_2 = input()
tempo_2 = tempo_2.split(" ")
tempo_2 = list(map(int, tempo_2))
tempo_2_1 = tempo_2[0] * 60 + tempo_2[1]
tempo_2_2 = tempo_2[2] * 60 + tempo_2[3]
diferença_2 = tempo_2_1 - tempo_2_2

tempo_3 = input()
tempo_3 = tempo_3.split(" ")
tempo_3 = list(map(int, tempo_3))
tempo_3_1 = tempo_3[0] * 60 + tempo_3[1]
tempo_3_2 = tempo_3[2] * 60 + tempo_3[3]
diferença_3 = tempo_3_1 - tempo_3_2

tempo_4 = input()
tempo_4 = tempo_4.split(" ")
tempo_4 = list(map(int, tempo_4))
tempo_4_1 = tempo_4[0] * 60 + tempo_4[1]
tempo_4_2 = tempo_4[2] * 60 + tempo_4[3]
diferença_4 = tempo_4_1 - tempo_4_2

tempo_5 = input()
tempo_5 = tempo_5.split(" ")
tempo_5 = list(map(int, tempo_5))
tempo_5_1 = tempo_5[0] * 60 + tempo_5[1]
tempo_5_2 = tempo_5[2] * 60 + tempo_5[3]
diferença_5 = tempo_5_1 - tempo_5_2

tempo_6 = input()
tempo_6 = tempo_6.split(" ")
tempo_6 = list(map(int, tempo_6))
tempo_6_1 = tempo_6[0] * 60 + tempo_6[1]
tempo_6_2 = tempo_6[2] * 60 + tempo_6[3]
diferença_6 = tempo_6_1 - tempo_6_2

tempo_7 = input()
tempo_7 = tempo_7.split(" ")
tempo_7 = list(map(int, tempo_7))
tempo_7_1 = tempo_7[0] * 60 + tempo_7[1]
tempo_7_2 = tempo_7[2] * 60 + tempo_7[3]
diferença_7 = tempo_7_1 - tempo_7_2

tempo_8 = input()
tempo_8 = tempo_8.split(" ")
tempo_8 = list(map(int, tempo_8))
tempo_8_1 = tempo_8[0] * 60 + tempo_8[1]
tempo_8_2 = tempo_8[2] * 60 + tempo_8[3]
diferença_8 = tempo_8_1 - tempo_8_2

diferenças = {
    "INICIO" : diferença_inicio,
    "LISBOA - SANTA IRIA DE AZOIA" : diferença_2,
    "SANTA IRIA DE AZOIA - FORTE DA CASA" : diferença_3,
    "FORTE DA CASA - VILA FRANCA DE XIRA" : diferença_4,
    "VILA FRANCA DE XIRA - CARREGADO" : diferença_5,
    "CARREGADO - AZAMBUJA" : diferença_6,
    "AZAMBUJA - CARTAXO" : diferença_7,
    "CARTAXO - SANTAREM" : diferença_8
}

anterior = ""
ultrapassagens = []

for i, (k, v) in enumerate(diferenças.items()):
        if v < 0:
            primeiro_lugar = nome_1
        else:
            primeiro_lugar = nome_2
        if anterior != primeiro_lugar:
            if anterior != "":
                ultrapassagem = primeiro_lugar + f" ULTRAPASSA em {k}"
                ultrapassagens.append(ultrapassagem)
        anterior = primeiro_lugar


for i in range(len(ultrapassagens)):
    print(ultrapassagens[i])

print(primeiro_lugar)