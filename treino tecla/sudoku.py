linha_1 = input()
linha_1 = linha_1.split(" ")
linha_2 = input()
linha_2 = linha_2.split(" ")
linha_3 = input()
linha_3 = linha_3.split(" ")
linha_4 = input()
linha_4 = linha_4.split(" ")
linha_5 = input()
linha_5 = linha_5.split(" ")
linha_6 = input()
linha_6 = linha_6.split(" ")
linha_7 = input()
linha_7 = linha_7.split(" ")
linha_8 = input()
linha_8 = linha_8.split(" ")
linha_9 = input()
linha_9 = linha_9.split(" ")

linhas = [linha_1, linha_2, linha_3, linha_4, linha_5, linha_6, linha_7, linha_8, linha_9]

invalido = False

for i in range(len(linhas)):
    for j in range(len(linhas[i-1])):
        number = linhas[i-1].count(linhas[i-1][j-1])
        if number >= 2:
            invalido = True

colunas = []
coluna = []

for i in range(9):
    for j in range(len(linhas)):
        coluna.append(linhas[j-1][i])
    colunas.append(coluna)
    coluna = []

for i in range(len(colunas)):
    for j in range(len(colunas[i-1])):
        number = colunas[i-1].count(colunas[i-1][j-1])
        if number >= 2:
            invalido = True

linha_temp = []
linhas_totais = []

for i in range(len(linhas)):
    for j in range(len(linhas)):
        linha_temp.append(linhas[i-1][0:3])

    linhas_totais.append(linha_temp)
    linha_temp = []

    for j in range(len(linhas)):
        linha_temp.append(linhas[i-1][3:6])

    linhas_totais.append(linha_temp)
    linha_temp = []

    for j in range(len(linhas)):
        linha_temp.append(linhas[i-1][6:9])

    linhas_totais.append(linha_temp)
    linha_temp = []

linhas_normais = []
linha_temp = []
count = 0

print(linhas_totais)


for i in range(len(linhas_normais)):
    for j in range(len(linhas_normais[i-1])):
        number = linhas_normais[i-1].count(linhas_normais[i-1][j-1])
        if number >= 2:
            invalido_2 = True
