linhas = []

numeros = input()
numeros = numeros.split(" ")
for i in range(int(numeros[0])):
    lista = input()
    lista = lista.split(" ")
    linhas.append(lista)

i = 0
j = 0

while True:
    if linhas[i][j] == 'E':
        j += 1
    if linhas[i][j] == 'S':
        i += 1
    if linhas[i][j] == 'N':
        i -= 1
    if linhas[i][j] == 'X':
        print("Tesouro")
        break
    if linhas[i][j] == 'A':
        print("Armadilha")
        break
    if linhas[i][j] == 'O':
        j -= 1

