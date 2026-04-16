k = int(input())

numeros_de_serie = []

for i in range(k):
    number = int(input())
    numeros_de_serie.append(number)

conta = numeros_de_serie[k - 1] - k

resultado = numeros_de_serie[k - 1] + (conta / k)

print(f"{resultado:.0f}")