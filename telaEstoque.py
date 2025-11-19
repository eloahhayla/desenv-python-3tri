import json
import urllib.request
url = "http://localhost:3002/produtos/estoque"
headers = {'Content-type': 'application/json', 'Accept': 'text/plain'}
def abrir():
    req = urllib.request.Request(
        url,
        headers = headers,
        method = "GET"
    )
    resposta = urllib.request.urlopen(req)
    res_json = json.loads(resposta.read().decode('utf8'))
    print(res_json)
    # ID - NOME - QUANTIDADE - CATEGORIA - PREÇO
    # 1 - Camiseta Básica - 10 - Roupas - 100.00
    print("ID - NOME - QUANTIDADE - CATEGORIA - PREÇO")
    # Usar o laço "FOR" para percorrer a lista "res_json"
    for produto in res_json:
        print(f"{produto['id_produto']} - {produto['nome']} - {produto['quantidade']}")