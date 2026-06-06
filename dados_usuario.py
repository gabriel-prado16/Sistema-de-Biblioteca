import os
import json
def carregar_dados_usuario(caminho_arquivo):
    if os.path.exists(caminho_arquivo):
        try:
            with open(caminho_arquivo, "r", encoding="utf-8") as arquivo:
                return json.load(arquivo)
        except json.JSONDecodeError:
            return {}
    return {}

def salvar_dados_usuario(caminho_arquivo, usuario, senha):
    dados = {"codigo": codigo, "nome": nome, "idade": idade, "telefone": telefone, "email": email, "cidade": cidade, "cpf": cpf, "emprestimos": 0, "multa": 0}
    with open(caminho_arquivo, "w", encoding="utf-8") as arquivo:
        json.dump(dados, arquivo, indent=4)
    return dados
