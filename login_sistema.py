import os
from funcoes_dados import carregar_dados, salvar_dados
from app_biblioteca import aplicativo_biblioteca

def tela_login_inicio():
    pasta_usuario = os.path.expanduser("~")
    caminhos_desktop = [
        os.path.join(pasta_usuario, "Desktop"),
        os.path.join(pasta_usuario, "Área de Trabalho"),
        os.path.join(pasta_usuario, "Area de Trabalho")
    ]
    
    desktop_real = caminhos_desktop
    for caminho in caminhos_desktop:
        if os.path.exists(caminho):
            desktop_real = caminho
            break
        else:
            pasta_user = "Dados do login"
            os.makedirs(pasta_user,exist_ok=True)
            
    pasta_dados = os.path.join(desktop_real, "appbiblioteca_dados")
    caminho_login = os.path.join(pasta_dados, "usuarios.json")
    
    if not os.path.exists(pasta_dados):
        os.makedirs(pasta_dados)
        
    dados_salvos = carregar_dados(caminho_login)
    
    while True:
        print("\n Olá! seja bem-vindo ao nosso sistema de bibliotecas! \n"
            " 01- digite 1 para fazer login em sua conta. \n"
            " 02- digite 2 para fazer cadastro e criar login e senha. \n"
            " 03- digite 3 para sair.")
        
        tela_login = int(input("digite aqui: "))
        
        if tela_login == 1:
            if not dados_salvos:
                print("\n[Erro] Nenhum usuário cadastrado ainda!")
            else:
                user_login = str(input("Digite seu usuário: "))
                senha_login = input("Digite sua senha: ")
                
                if user_login == dados_salvos.get("usuario") and senha_login == dados_salvos.get("senha"):
                    print("\n[Sucesso] Login realizado com sucesso! Abrindo aplicativo...")
                    aplicativo_biblioteca()
                    break
                else:
                    print("\n[Erro] Usuário ou senha incorretos!")
        
        elif tela_login == 2:
            usuario = str(input("digite um nome de usuário, apenas letras: "))
            senha = input("digite uma senha: ")
            dados_salvos = salvar_dados(caminho_login, usuario, senha)
            print(f"\n[Sucesso] Cadastro realizado! Salvo na Área de Trabalho.")
            
        elif tela_login == 3:
            print("Saindo do sistema... Até logo!")
            break
