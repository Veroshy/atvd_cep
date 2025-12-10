import requests
from teste_banquin import *

cep = input("digite o seu cep: ")

cep = cep.replace("-", "").replace(".", "").replace(" ", "")
link = f"https://viacep.com.br/ws/{cep}/json/"
dados = requests.get(link).json()

cep = dados["cep"]
logradouro = dados["logradouro"]
bairro = dados["bairro"]
localidade = dados["localidade"]
uf = dados["uf"]

criar_banco()
inserir_valor(cep, logradouro, bairro, localidade, uf)

for linha in ver_banco():
    print(linha)
