capacidade = int(input())
horas = int(input())
diferentes_bits_n = int(input())
diferentes_bits = []

for i in range(diferentes_bits_n):
    bits_temp = int(input())
    diferentes_bits.append(bits_temp)

capacidade_b = capacidade * 1024 * 1024 * 1024 * 8
horas_s = horas * 3600

bits_sec = capacidade_b / horas_s

bits_possiveis = []

for i in range(len(diferentes_bits)):
    if diferentes_bits[i-1] < bits_sec:
        bits_possiveis.append(diferentes_bits[i-1])

if len(bits_possiveis) == 0:
    print(0)
else:
    max_bit = max(bits_possiveis)
    print(max_bit)