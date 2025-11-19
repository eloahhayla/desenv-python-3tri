import json
import urllib.request
url = "http://localhost:3002/produtos/estoque"
headers = {'Content-type': 'application/json', 'Accept': 'text/plain'}
def abrir():
    print("###########################")
    print("### Cadastro de produto ###")
    print("###########################")
    nome = input("Nome: \n")
    descricao = input("Decrição: \n")
    preco = input("Preço: \n")
    quantidade = input("Quantidade: \n")
    categoria = input("Categoria: \n")
    foto = input("Foto \n")
    # criar um objeto com os dados, e enviar para o link da API
    # usando o brlib.request