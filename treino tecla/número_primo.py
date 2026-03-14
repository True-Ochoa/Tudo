numero = int(input())

primo = True

for i in range(2, numero):
    if i != numero:
        if numero % i == 0:
            primo = False

if primo == True:
    print(1)
else:
    print(0)