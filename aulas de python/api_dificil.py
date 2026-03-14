import requests

def list():
    url = requests.get('https://68262914397e48c913153191.mockapi.io/chaleira')
    print(url.json())
    print(url.status_code)

def add():
    name = input("Enter name: ")
    age = input("Enter age: ")
    gender = input("Enter gender: ")
    data = {
        'name': name,
        'age': age,
        'gender': gender
    }
    url = requests.post('https://68262914397e48c913153191.mockapi.io/chaleira', json=data)
    print(url.status_code)

def delete():
    id = input("Enter id:")
    url = requests.delete(f'https://68262914397e48c913153191.mockapi.io/chaleira/{id}')
    print(url.status_code)

while True:
    option = input("Hello! Select an option:\n1- List api data\n2- add data\n3-delete data\n4-close (escape)\n")
    if option == '1':
        list()
    elif option == '2':
        add()
    elif option == '3':
        delete()
    elif option == '4':
        print("Bye!")
        break
        