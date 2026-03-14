kilometros = float(input())

while kilometros <= 0 or kilometros >= 100000:
    print("enter another value for km!")
    kilometros = float(input())

litros = float(input())

while litros < 0 or litros >= 100:
    print("enter another value for l!")
    litros = float(input())

media_normal = litros / kilometros

consumo_medio = media_normal * 100

consumo_medio = round(consumo_medio, 2)

print(consumo_medio)