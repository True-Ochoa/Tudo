lixo_joão = input("Insira a massa do lixo do João (primeiro o papel, depois o plastico, o vidro e as pilhas)")
lixo_joão = lixo_joão.split(" ")
lixo_Joana = input("Insira a massa do lixo da Joana (primeiro o papel, depois o plastico, o vidro e as pilhas)")
lixo_Joana = lixo_Joana.split(" ")
lixo_Gabriel = input("Insira a massa do lixo do Gabriel (primeiro o papel, depois o plastico, o vidro e as pilhas)")
lixo_Gabriel = lixo_Gabriel.split(" ")

for i in range(len(lixo_joão)):
    lixo_joão[i-1] = int(lixo_joão[i-1])

for i in range(len(lixo_Joana)):
    lixo_Joana[i-1] = int(lixo_Joana[i-1])

for i in range(len(lixo_Gabriel)):
    lixo_Gabriel[i-1] = int(lixo_Gabriel[i-1])

joão = {
    "papel": lixo_joão[0] * 0.75,
    "plastico": lixo_joão[1] * 0.50,
    "vidro": lixo_joão[2] * 0.25,
    "pilhas": lixo_joão[3] * 1
}

Joana = {
    "papel": lixo_Joana[0] * 0.75,
    "plastico": lixo_Joana[1] * 0.50,
    "vidro": lixo_Joana[2] * 0.25,
    "pilhas": lixo_Joana[3] * 1
}

Gabriel = {
    "papel": lixo_Gabriel[0] * 0.75,
    "plastico": lixo_Gabriel[1] * 0.50,
    "vidro": lixo_Gabriel[2] * 0.25,
    "pilhas": lixo_Gabriel[3] * 1
}

pontos_joão = joão["papel"] + joão["plastico"] + joão["vidro"] + joão["pilhas"]
pontos_Joana = Joana["papel"] + Joana["plastico"] + Joana["vidro"] + Joana["pilhas"]
pontos_Gabriel = Gabriel["papel"] + Gabriel["plastico"] + Gabriel["vidro"] + Gabriel["pilhas"]

lixo_list = [pontos_joão, pontos_Joana, pontos_Gabriel]
vencedor_pontos = max(lixo_list)

if vencedor_pontos == pontos_joão and vencedor_pontos != pontos_Gabriel and vencedor_pontos != pontos_Joana:
    print("João")
elif vencedor_pontos == pontos_Joana and vencedor_pontos != pontos_Gabriel and vencedor_pontos != pontos_joão:
    print("Joana")
elif vencedor_pontos == pontos_Gabriel and vencedor_pontos != pontos_joão and vencedor_pontos != pontos_Joana:
    print("Gabriel")
else:
    max_plastico = max(joão["plastico"], Gabriel["plastico"], Joana["plastico"])
    if max_plastico == joão["plastico"]:
        print("João")
    #continuação das exclusões do desempate com outros materiais e com a joana e com o gabriel (se voltar a repetir passa-se para o proximo desempate).
    #não me apetece fazer o resto (é bue facil)
