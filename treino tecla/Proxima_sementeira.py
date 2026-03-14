estação_do_ano = input().lower()
semente_colhida = input().lower()

sementes_possiveis = ["milho", "girassol", "centeio"]


sementes_possiveis.remove(semente_colhida)


if estação_do_ano == "outono":
    try:
        sementes_possiveis.remove("girassol")
    except:
        pass

elif estação_do_ano == "primavera":
    try:
        sementes_possiveis.remove("milho")
    except:
        pass

elif estação_do_ano == "verão" or estação_do_ano == "inverno":
    for i in range(len(sementes_possiveis)):
        if sementes_possiveis[i-1] != "centeio":
            del(sementes_possiveis[i-1])

if semente_colhida == "girassol" and estação_do_ano != "primavera":
    try:
        sementes_possiveis.remove("centeio")
    except:
        pass

if len(sementes_possiveis) > 1:
    for i in range(len(sementes_possiveis)):
        if sementes_possiveis[i-1] != "centeio":
            del(sementes_possiveis[i-1])

print(sementes_possiveis[0])