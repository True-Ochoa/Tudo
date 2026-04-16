mercados = input()
mercados = mercados.split(" ")
mercados = list(map(int, mercados))

supermercados = mercados[0]
hipermercados = mercados[1]

quantidade = input()
quantidade = quantidade.split(" ")
quantidade = list(map(int, quantidade))

volun_armazem = quantidade[0]
volun_supermercado = quantidade[1]
volun_hipermerdado = quantidade[2]

assegurados = int(input())

voluntarios_precisos = supermercados * volun_supermercado + hipermercados * volun_hipermerdado + volun_armazem

faltam = voluntarios_precisos - assegurados

if faltam < 0:
    print(0)
else:
    print(faltam)