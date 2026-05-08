n = int(input())

cidadaos = []

for i in range(n):
    dict_temp = {
        "num_true" : i,
        "amigos" : ""
    }

    cidadaos.append(dict_temp)
    print(dict_temp)

k = int(input())

for i in range(k):
    input_temp = input()
    input_temp = input_temp.split(" ")
    input_temp[1] = int(input_temp[1])
    input_temp[2] = int(input_temp[2])
    if input_temp[0] == "A":
        if cidadaos[input_temp[1]]["num_true"] < cidadaos[input_temp[2]]["num_true"]:
            merged = cidadaos[input_temp[1]] | cidadaos[input_temp[2]]
            cidadaos[i] = merged
            del cidadaos[i + 1]
            cidadaos[i]["amigos"] += str(input_temp[1]) + str(input_temp[2])
        else:
            merged = cidadaos[input_temp[2]] | cidadaos[input_temp[1]]
            cidadaos[i] = merged
            del cidadaos[i + 1]
            cidadaos[i]["amigos"] += str(input_temp[1]) + str(input_temp[2])

    print(cidadaos)

