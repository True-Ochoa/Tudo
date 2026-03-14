import requests

#url = requests.get('https://68262914397e48c913153191.mockapi.io/chaleira')

#jogadores = url.json()

#for jogador in jogadores:
    #print(jogador['name'])


data = {
    "name": "Manuel",
    "age": "20",
    "gender": "male"
}

#response = requests.patch('https://68262914397e48c913153191.mockapi.io/chaleira/100', json=data)

#print(response.status_code)

response = requests.delete('https://68262914397e48c913153191.mockapi.io/chaleira/100')

print(response.status_code)