import requests

url = requests.get('https://6839bdab6561b8d882b18819.mockapi.io/texts')

print(url.status_code)

dict = {
    'Nome' : 'Manuel',
    'Idade' : '14',
    'Sexo ' : 'Masculino'
}

url = requests.post('https://6839bdab6561b8d882b18819.mockapi.io/texts', json=dict)

print(url.status_code)


dict_novo = {
    'Nome' : 'Pedro',
    'Idade' : '15',
    'Sexo ' : 'aaaaaaaaa'
}

url = requests.patch('https://6839bdab6561b8d882b18819.mockapi.io/texts/1', json=dict_novo)


print(url.status_code)

