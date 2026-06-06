import json
import os

def carregar_dados(caminho_login):
    if os.path.exists(caminho_login):
        try:
            with open(caminho_login, "r", encoding="utf-8") as arquivo:
                return json.load(arquivo)
        except json.JSONDecodeError:
            return {}
    return {}

def salvar_dados(caminho_login, usuario, senha):
    dados = {"usuario": usuario, "senha": senha}
    with open(caminho_login, "w", encoding="utf-8") as arquivo:
        json.dump(dados, arquivo, indent=4)
    return dados
