coords_p = input()
coords_p = coords_p.split(" ")
x_p = coords_p[0]
y_p = coords_p[1]

coords_v1 = input()
coords_v1 = coords_v1.split(" ")
x_v1 = coords_v1[0]
y_v1 = coords_v1[1]

coords_v2 = input()
coords_v2 = coords_v2.split(" ")
x_v2 = coords_v2[0]
y_v2 = coords_v2[1]

exterior = False

if x_p >= x_v1 or x_p <= x_v2:
    exterior = True

if y_p <= y_v1 or y_p >= y_v2:
    exterior = True

if exterior == True:
    print("0")
else:
    print("1")

    