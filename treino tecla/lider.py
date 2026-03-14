n = int(input())
m = int(input())

list_num = []

for i in range(n):
    list_num.append(i+1)

true_index = n + m

for i in range(len(list_num) - 1):
    if true_index > (len(list_num) -1) and true_index < 2 * (len(list_num) - 1):
        true_index = (true_index) - (len(list_num) + 1)
    else:
        if true_index > 2 * (len(list_num) - 1):
            true_index = ((true_index) - (len(list_num) + 1)) - (len(list_num))
        else:
            true_index = true_index + m
            if true_index > (len(list_num) -1):
                true_index = (true_index) - (len(list_num))
    next_index = true_index + m
    if next_index == true_index:
        del list_num[true_index - 1]
    else:
        del list_num[true_index]
        true_index = next_index

    if len(list_num) == 2:
        del list_num[true_index]
        break




    print(list_num)
    
