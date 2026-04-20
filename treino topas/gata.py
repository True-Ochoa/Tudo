list_1 = ["1", "2", "3", "4", "5", "6", "7", "8", "9", "0"]
list_2 = ["Q", "W", "E", "R", "T", "Y", "U", "I", "O", "P"]
list_3 = ["A", "S", "D", "F", "G", "H", "J", "K", "L"]
list_4 = ["Z", "X", "C", "V", "B", "N", "M"]

nums = input()
nums = nums.split(" ")
num_1 = nums[0]
num_2 = nums[1]

if num_1 in list_1:
    true_list_1 = list_1[::]
    index_1 = true_list_1.index(num_1)
elif num_1 in list_2:
    true_list_1 = list_2[::]
    index_1 = true_list_1.index(num_1)
elif num_1 in list_3:
    true_list_1 = list_3[::]
    index_1 = true_list_1.index(num_1)
elif num_1 in list_4:
    true_list_1 = list_4[::]
    index_1 = true_list_1.index(num_1)

if num_2 in list_1:
    true_list_2 = list_1[::]
    index_2 = true_list_2.index(num_2)
elif num_2 in list_2:
    true_list_2 = list_2[::]
    index_2 = true_list_2.index(num_2)
elif num_2 in list_3:
    true_list_2 = list_3[::]
    index_2 = true_list_2.index(num_2)
elif num_2 in list_4:
    true_list_2 = list_4[::]
    index_2 = true_list_2.index(num_2)

broken_1 = False
broken_2 = False
final_str = ""

while broken_1 == False or broken_2 == False:
    if index_1 <= len(true_list_1) - 1:
        final_str += true_list_1[index_1]
        index_1 += 2
    else:
        broken_1 = True
    if index_2 <= len(true_list_2) - 1:
        final_str += true_list_2[index_2]
        index_2 += 2
    else:
        broken_2 = True

print(final_str)