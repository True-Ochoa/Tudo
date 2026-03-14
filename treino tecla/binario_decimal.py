num_1 = input()
num_2 = input()
num_3 = input()
num_4 = input()
num_5 = input()
num_6 = input()
num_7 = input()
num_8 = input()

nums = [num_1, num_2, num_3, num_4, num_5, num_6, num_7, num_8]
nums_str = "".join(nums)

answer = int(nums_str, 2)
print(answer)