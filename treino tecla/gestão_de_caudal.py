horas = int(input("Horas do dia:"))

volume_armazenado = 91000

volume_recebido = 2000
volume_retirado = 1000
comportas = list()
comportas.append(1)

i = 0
while i <= 22:
    if volume_armazenado < 100000 and volume_armazenado >= 90000:
        volume_armazenado += volume_recebido
        comportas.append(1)
        i += 1
        print(volume_armazenado)
    else:
        while volume_armazenado > 90000:
            volume_armazenado -= volume_retirado
            comportas.append(2)
            i += 1
            print(volume_armazenado)
            if i == 23:
                break


print(comportas)

if comportas[horas] == 1:
    print(str(horas) + ": uma comporta")
else:
    print(str(horas) + ": duas comporta")