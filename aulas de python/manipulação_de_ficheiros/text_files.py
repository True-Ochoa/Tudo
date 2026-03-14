with open("aula.txt", "r", encoding = "utf-8") as file:
    data = file.read(1)
    print(data)
    data = file.read()
    print(data)
    for line in file:
        print(line)

signature = input("who's the authour?\n")

with open("aula.txt", "a", encoding = "utf-8") as file:
    file.write("\nbut nobody came")
    while True:
        more = input("Do you want to write something else?\n").lower()
        if more == 'yes':
            text = input("What do you want to write?\n")
            file.write(text + "\n")
            file.write(signature + "\n")
        else:
            break

file.close()