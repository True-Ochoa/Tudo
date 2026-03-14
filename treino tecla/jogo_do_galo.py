next = int(input())
first_line_str = input()
first_line_str = first_line_str.split(" ")
second_line_str = input()
second_line_str = second_line_str.split(" ")
third_line_str = input()
third_line_str = third_line_str.split(" ")

first_line = [int(first_line_str[0]), int(first_line_str[1]), int(first_line_str[2])]
second_line = [int(second_line_str[0]), int(second_line_str[1]), int(second_line_str[2])]
third_line = [int(third_line_str[0]), int(third_line_str[1]), int(third_line_str[2])]

possivel_real = False
aonde = []

def verificar_linhas(possivel):
    if (first_line[0] + first_line[1] + first_line[2] == 3) or (first_line[0] + first_line[1] + first_line[2] == -3):
        possivel = True
    elif (second_line[0] + second_line[1] + second_line[2] == 3) or (second_line[0] + second_line[1] + second_line[2] == -3):
        possivel = True
    elif (third_line[0] + third_line[1] + third_line[2] == 3) or (third_line[0] + third_line[1] + third_line[2] == -3):
        possivel = True
    elif (first_line[0] + second_line[0] + third_line[0] == 3) or (first_line[0] + second_line[0] + third_line[0] == -3):
        possivel = True
    elif (first_line[1] + second_line[1] + third_line[1] == 3) or (first_line[1] + second_line[1] + third_line[1] == -3):
        possivel = True
    elif (first_line[2] + second_line[2] + third_line[2] == 3) or (first_line[2] + second_line[2] + third_line[2] == -3):
        possivel = True
    elif (first_line[0] + second_line[1] + third_line[2] == 3) or (first_line[0] + second_line[1] + third_line[2] == -3):
        possivel = True
    elif (first_line[2] + second_line[1] + third_line[0] == 3) or (first_line[2] + second_line[1] + third_line[0] == -3):
        possivel = True
    return possivel

for i in range(len(first_line)):
    if first_line[i] == 0:
        first_line[i] =  next
        possivel_real_2 = verificar_linhas(possivel_real)
        if possivel_real_2 == True:
            aonde = [1, i + 1]
        else:
            first_line[i] = 0

for i in range(len(second_line)):
    if second_line[i] == 0:
        second_line[i] = next
        possivel_real_2 = verificar_linhas(possivel_real)
        if possivel_real_2 == True:
            aonde = [2, i + 1]
        else:
            second_line[i] = 0

for i in range(len(third_line)):
    if third_line[i] == 0:
        third_line[i] = next
        possivel_real_2 = verificar_linhas(possivel_real)
        if possivel_real_2 == True:
            aonde = [3, i + 1]
        else:
            third_line[i] = 0

if aonde == []:
    print(0)
else:
    print(aonde[0], aonde[1])