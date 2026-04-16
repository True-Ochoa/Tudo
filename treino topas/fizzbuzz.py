cenarios = int(input())
numeros = []

for i in range(cenarios):
    numero_temp = int(input())
    numeros.append(numero_temp)

for i in range(len(numeros)):
    if numeros[i] % 3 == 0 and numeros[i] % 5 == 0:
        print("FizzBuzz")
    elif numeros[i] % 3 == 0 and numeros[i] % 5 != 0:
        print("Fizz")
    elif numeros[i] % 3 != 0 and numeros[i] % 5 == 0:
        print("Buzz")
    if numeros[i] % 3 != 0 and numeros[i] % 5 != 0:
        print(numeros[i])
    
