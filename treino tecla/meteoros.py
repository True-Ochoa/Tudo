retangulo = input()

retangulo = retangulo.split(" ")

x1 = 0
x2 = 0
y1 = 0
y2 = 0

for i in range(len(retangulo)):
    retangulo[i-1] = int(retangulo[i-1])

x1 = retangulo[0]
y1 = retangulo[1]
x2 = retangulo[2]
y2 = retangulo[3]

linhas = int(input())
coords = []

for i in range(linhas):
    x_y = input()
    x_y = x_y.split(" ")
    for j in range(len(x_y)):
        x_y[j-1] = int(x_y[j-1])
    coords.append(x_y)

impact = 0

for i in range(len(coords)):
    outside = False
    x = coords[i-1][0]
    y = coords[i-1][1]
    if x < x1 or x > x2:
        outside = True
    if y > y1 or y < y2:
        outside = True
    if outside == False:
        impact += 1

print(impact)