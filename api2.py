import requests

url = "https://pokeapi.co/api/v2/pokemon/aaaa"

response = requests.get(url)

if response.status_code == 200:
    data = response.json()

    print("Nome:", data["name"])
    print("Altura:", data["height"])
    print("Peso:", data["weight"])

    print("\nHabilidades:")
    for ability in data["abilities"]:
        print("-", ability["ability"]["name"])

    print("\nTipos:")
    for t in data["types"]:
        print("-", t["type"]["name"])
else:
    print("Erro na requisição:", response.status_code)
