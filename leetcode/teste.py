tempo_2 = input()
tempo_2 = tempo_2.split(" ")
tempo_2 = list(map(int, tempo_2))
tempo_2_1 = tempo_2[0] * 60 + tempo_2[1]
tempo_2_2 = tempo_2[2] * 60 + tempo_2[3]

print(tempo_2_1)
print(tempo_2_2)