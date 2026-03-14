num = int(input())

binario = bin(num)

len_bin = len(binario)

binario = binario[2:len_bin]

sum = 0

for i in range(len(binario)):
    sum += int(binario[i-1])

print(sum)