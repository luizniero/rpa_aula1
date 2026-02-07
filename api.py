import requests

url = "https://jsonplaceholder.typicode.com/posts"

response = requests.get(url)

# Verifica se a requisição deu certo
if response.status_code == 200:
    posts = response.json()

    # Mostra os 5 primeiros posts
    for post in posts[:5]:
        print(f"ID: {post['id']}")
        print(f"Título: {post['title']}")
        print(f"Conteúdo: {post['body']}")
        print("-" * 40)
else:
    print("Erro na requisição:", response.status_code)
