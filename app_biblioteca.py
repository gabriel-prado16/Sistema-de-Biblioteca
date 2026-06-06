import tkinter as tk
from tkinter import messagebox, simpledialog
import random
import os
from datetime import datetime, timedelta
import json
from dados_usuario import carregar_dados_usuario, salvar_dados_usuario


def aplicativo_biblioteca():
    MAX_LIVROS = 1000
    MAX_USUARIOS = 500
    LIMITE_EMPRESTIMOS = 3
    DIAS_EMPRESTIMO = 7
    MULTA_POR_DIA = 2.00
    
    # DICIONÁRIOS
    livros = {}
    usuarios = {}
    multas = {}

    # LISTAS
    emprestimos = []
    historico = []
    logs = []
    
    janela = tk.Tk()
    janela.title("Sistema de Biblioteca")
    janela.geometry("1250x820")
    janela.configure(bg="#dfe6e9")

    tk.Label(janela, text="SISTEMA DE BIBLIOTECA", font=("Arial", 24, "bold"), bg="#0984e3", fg="white", pady=15).pack(fill="x")
    frame = tk.Frame(janela, bg="#dfe6e9")
    frame.pack(pady=10)
    
    def escrever(texto):
        area.insert(tk.END, texto + "\n")
        area.see(tk.END)

    def gerar_codigo(dicionario, inicio, fim):
        codigo = random.randint(inicio, fim)
        while codigo in dicionario:
            codigo = random.randint(inicio, fim)
        return codigo

    def limpar_tela():
        area.delete(1.0, tk.END)

    def obter_caminho_pasta():
        pasta_usuario = os.path.expanduser("~")
        possiveis_caminhos = [
            os.path.join(pasta_usuario, "OneDrive", "Desktop"),
            os.path.join(pasta_usuario, "OneDrive", "Área de Trabalho"),
            os.path.join(pasta_usuario, "Desktop"),
            os.path.join(pasta_usuario, "Área de Trabalho")
        ]
        
        caminho_base = pasta_usuario
        for caminho in possiveis_caminhos:
            if os.path.exists(caminho):
                caminho_base = caminho
                break
                
        pasta_sistema = os.path.join(caminho_base, "Sistema_Biblioteca")
        if not os.path.exists(pasta_sistema):
            os.makedirs(pasta_sistema)
            
        return pasta_sistema

    caminho_arquivo = os.path.join(obter_caminho_pasta(), "relatorio_biblioteca.txt")
    if os.path.exists(caminho_arquivo):
        try:
            with open(caminho_arquivo, "r", encoding="utf-8") as f:
                for linha in f:
                    partes = linha.strip().split("|")
                    if partes[0] == "DADOS_LIVRO" and len(partes) >= 10:
                        cod = int(partes[1])
                        livros[cod] = {
                            "codigo": cod, "titulo": partes[2], "autor": partes[3], "categoria": partes[4],
                            "quantidade": int(partes[5]), "paginas": int(partes[6]), "ano": int(partes[7]),
                            "editora": partes[8], "disponivel": int(partes[9]),
                            "lingua_livro": partes[10] if len(partes) > 10 else "",
                            "estante": partes[11] if len(partes) > 11 else "",
                            "classificacao_indicativa": partes[12] if len(partes) > 12 else "",
                            "ano_lancamento": partes[13] if len(partes) > 13 else ""
                        }
                    elif partes[0] == "DADOS_USUARIO" and len(partes) >= 11:
                        cod = int(partes[1])
                        usuarios[cod] = {
                            "codigo": cod, "nome": partes[2], "idade": int(partes[3]), "telefone": partes[4],
                            "email": partes[5], "cidade": partes[6], "cpf": partes[7],
                            "emprestimos": int(partes[8]), "multa": float(partes[9]),
                            "categoria_favorita": partes[10] if len(partes) > 10 else "",
                            "classificacao_usuario": partes[11] if len(partes) > 11 else "",
                            "escritor_favorito": partes[12] if len(partes) > 12 else ""
                        }
        except Exception:
            pass

    def _registrar_log(acao, detalhes=""):
        """Registra uma entrada na lista de logs."""
        entrada = {
            "timestamp": str(datetime.now()),
            "acao": acao,
            "detalhes": detalhes
        }
        logs.append(entrada)

    # ------------------------------------------------------------------ #
    #  FUNÇÃO DE CÁLCULO DE MULTA POR ATRASO                              #
    # ------------------------------------------------------------------ #
    def calcular_multa_atraso(data_devolucao_prevista_str):
        """
        Recebe a data prevista de devolução (string 'YYYY-MM-DD').
        Compara com a data atual e retorna (dias_atraso, valor_multa).
        - Sem atraso  → dias_atraso = 0, valor_multa = 0.0
        - Com atraso  → cada dia extra soma R$ MULTA_POR_DIA (2,00).
        Exemplo: prevista 12/03/26, devolvido 15/03/26 → 3 dias × 2,00 = R$ 6,00
        """
        data_prevista = datetime.strptime(data_devolucao_prevista_str, "%Y-%m-%d").date()
        data_hoje = datetime.now().date()
        dias_atraso = (data_hoje - data_prevista).days
        if dias_atraso <= 0:
            return 0, 0.0
        valor_multa = dias_atraso * MULTA_POR_DIA
        return dias_atraso, valor_multa
    # ------------------------------------------------------------------ #

    def cadastrar_usuario():
        if len(usuarios) >= MAX_USUARIOS:
            return messagebox.showwarning("Limite", "Limite máximo de usuários atingido!", parent=janela)
        nome = simpledialog.askstring("Usuário", "Digite o nome:", parent=janela)
        idade = simpledialog.askinteger("Usuário", "Digite a idade:", parent=janela)
        telefone = simpledialog.askstring("Usuário", "Digite o telefone:", parent=janela)
        email = simpledialog.askstring("Usuário", "Digite o e-mail:", parent=janela)
        cpf = simpledialog.askstring("Usuário", "Digite seu CPF:", parent=janela)
        cidade_input = simpledialog.askstring("Usuário", "Digite a sua cidade:", parent=janela)
        categoria_favorita = simpledialog.askstring("Usuário", "Digite sua categoria favorita:", parent=janela)
        classificacao_usuario = simpledialog.askstring("Usuário", "Digite qual classificação de livro você procura (faixa etária):", parent=janela)
        escritor_favorito = simpledialog.askstring("Usuário", "Digite qual seu escritor favorito:", parent=janela)
        
        cidade = cidade_input if cidade_input else ""
        if all([nome, idade, telefone, email]):
            codigo = gerar_codigo(usuarios, 1000, 9999)
            usuarios[codigo] = {
                "codigo": codigo, "nome": nome, "idade": idade, "telefone": telefone,
                "email": email, "cidade": cidade, "cpf": cpf if cpf else "",
                "emprestimos": 0, "multa": 0,
                "categoria_favorita": categoria_favorita if categoria_favorita else "",
                "classificacao_usuario": classificacao_usuario if classificacao_usuario else "",
                "escritor_favorito": escritor_favorito if escritor_favorito else ""
            }
            multas[codigo] = {"pagas": [], "pendentes": []}
            _registrar_log("cadastro_usuario", f"Usuário '{nome}' cadastrado com código {codigo}")
            escrever(f"=== USUÁRIO CADASTRADO ===\nCódigo: {codigo}\nNome: {nome}\nE-mail: {email}\nTelefone: {telefone}\n==========================")
            messagebox.showinfo("Cadastro", f"Usuário cadastrado!\nCódigo: {codigo}", parent=janela)
            salvar_dados_usuario(usuarios[codigo])
        else:
            messagebox.showerror("Erro", "Preencha todos os campos!", parent=janela)

    def cadastrar_livro():
        if len(livros) >= MAX_LIVROS:
            return messagebox.showwarning("Limite", "Limite máximo de livros atingido!", parent=janela)

        titulo = simpledialog.askstring("Livro", "Digite o título:", parent=janela)
        autor = simpledialog.askstring("Livro", "Digite o autor:", parent=janela)
        categoria = simpledialog.askstring("Livro", "Digite a categoria:", parent=janela)
        quantidade = simpledialog.askinteger("Livro", "Digite a quantidade:", parent=janela)
        lingua_livro = simpledialog.askstring("Livro", "Digite a língua do livro (ex: PT-BR):", parent=janela)
        estante = simpledialog.askstring("Livro", "Digite em qual estante estará o livro:", parent=janela)
        classificacao_indicativa = simpledialog.askstring("Livro", "Digite a classificação indicativa do livro:", parent=janela)
        ano_lancamento = simpledialog.askstring("Livro", "Digite o ano de lançamento do livro:", parent=janela)
        paginas = 0
        ano = 0
        editora = ""

        if all([titulo, autor, categoria, quantidade]):
            codigo = gerar_codigo(livros, 10000, 99999)
            livros[codigo] = {
                "codigo": codigo, "titulo": titulo, "autor": autor, "categoria": categoria,
                "quantidade": quantidade, "paginas": paginas, "ano": ano, "editora": editora,
                "disponivel": quantidade,
                "lingua_livro": lingua_livro if lingua_livro else "",
                "estante": estante if estante else "",
                "classificacao_indicativa": classificacao_indicativa if classificacao_indicativa else "",
                "ano_lancamento": ano_lancamento if ano_lancamento else ""
            }
            _registrar_log("cadastro_livro", f"Livro '{titulo}' cadastrado com código {codigo}")
            escrever(f"=== LIVRO CADASTRADO ===\nCódigo: {codigo}\nTítulo: {titulo}\nAutor: {autor}\nCategoria: {categoria}\nQuantidade: {quantidade}\n========================")
            messagebox.showinfo("Livro", f"Livro cadastrado!\nCódigo: {codigo}", parent=janela)
        else:
            messagebox.showerror("Erro", "Preencha todos os campos!", parent=janela)

    def emprestar_livro():
        codigo_usuario = simpledialog.askinteger("Empréstimo", "Código do usuário:", parent=janela)
        codigo_livro = simpledialog.askinteger("Empréstimo", "Código do livro:", parent=janela)

        if codigo_usuario not in usuarios or codigo_livro not in livros:
            return messagebox.showerror("Erro", "Usuário ou livro não encontrado!", parent=janela)

        usuario = usuarios[codigo_usuario]
        livro = livros[codigo_livro]

        if usuario["emprestimos"] >= LIMITE_EMPRESTIMOS:
            messagebox.showwarning("Limite", "Usuário atingiu o limite de empréstimos!", parent=janela)
        elif livro["disponivel"] <= 0:
            messagebox.showwarning("Indisponível", "Livro indisponível no momento!", parent=janela)
        else:
            data_emprestimo = datetime.now()
            # Prazo de devolução: 1 mês após o empréstimo
            data_devolucao = data_emprestimo + timedelta(days=30)
            emprestimos.append({
                "usuario": usuario["nome"], "codigo_usuario": codigo_usuario,
                "livro": livro["titulo"], "codigo_livro": codigo_livro,
                "data_emprestimo": str(data_emprestimo.date()),
                "data_devolucao": str(data_devolucao.date())
            })
            usuario["emprestimos"] += 1
            livro["disponivel"] -= 1
            _registrar_log("emprestimo", f"Usuário '{usuario['nome']}' pegou o livro '{livro['titulo']}' | Devolução prevista: {data_devolucao.date()}")
            escrever(f"=== EMPRÉSTIMO ===\nUsuário: {usuario['nome']}\nLivro: {livro['titulo']}\nDevolução prevista: {data_devolucao.date()}\n==================")
            messagebox.showinfo("Sucesso", f"Empréstimo realizado!\nDevolução prevista: {data_devolucao.date()}", parent=janela)

    def devolver_livro():
        codigo_usuario = simpledialog.askinteger("Devolução", "Código do usuário:", parent=janela)
        codigo_livro = simpledialog.askinteger("Devolução", "Código do livro:", parent=janela)

        if codigo_usuario in usuarios and codigo_livro in livros:
            usuario = usuarios[codigo_usuario]
            livro = livros[codigo_livro]

            # Busca o empréstimo ativo para obter a data prevista de devolução
            emprestimo_ativo = None
            for emp in emprestimos:
                if emp["codigo_usuario"] == codigo_usuario and emp["codigo_livro"] == codigo_livro:
                    emprestimo_ativo = emp
                    break

            if emprestimo_ativo:
                dias_atraso, multa = calcular_multa_atraso(emprestimo_ativo["data_devolucao"])
                emprestimos.remove(emprestimo_ativo)
            else:
                # Empréstimo não encontrado na lista: sem data de referência, sem multa
                dias_atraso, multa = 0, 0.0

            usuario["emprestimos"] -= 1
            livro["disponivel"] += 1
            usuario["multa"] += multa

            if codigo_usuario not in multas:
                multas[codigo_usuario] = {"pagas": [], "pendentes": []}
            if multa > 0:
                multas[codigo_usuario]["pendentes"].append({
                    "livro": livro["titulo"],
                    "dias_atraso": dias_atraso,
                    "valor": multa,
                    "data": str(datetime.now().date())
                })

            historico.append({
                "acao": "devolucao", "usuario": usuario["nome"], "livro": livro["titulo"],
                "dias_atraso": dias_atraso, "multa": multa, "data": str(datetime.now().date())
            })
            _registrar_log("devolucao", f"Usuário '{usuario['nome']}' devolveu '{livro['titulo']}' | Atraso: {dias_atraso} dias | Multa: R$ {multa:.2f}")

            if dias_atraso > 0:
                escrever(f"=== DEVOLUÇÃO ===\nUsuário: {usuario['nome']}\nLivro: {livro['titulo']}\nAtraso: {dias_atraso} dia(s)\nMulta: R$ {multa:.2f} ({dias_atraso} × R$ {MULTA_POR_DIA:.2f})\n=================")
                messagebox.showinfo("Devolução", f"Livro devolvido com atraso!\n{dias_atraso} dia(s) de atraso\nMulta: R$ {multa:.2f}", parent=janela)
            else:
                escrever(f"=== DEVOLUÇÃO ===\nUsuário: {usuario['nome']}\nLivro: {livro['titulo']}\nDevolução no prazo! Sem multa.\n=================")
                messagebox.showinfo("Devolução", "Livro devolvido no prazo!\nSem multa.", parent=janela)
        else:
            messagebox.showerror("Erro", "Usuário ou livro inválido!", parent=janela)

    def pagar_multa():
        codigo_usuario = simpledialog.askinteger("Multa", "Código do usuário:", parent=janela)
        valor = simpledialog.askfloat("Multa", "Valor a pagar (R$):", parent=janela)
        pagar_agrdps = simpledialog.askstring("Multa", "Pagamento feito agora ou parcelado?:", parent=janela)
        parcelas = 1
        
        if pagar_agrdps:
            pagar_agrdps = pagar_agrdps.lower()
        
        if pagar_agrdps == "agora":
            pass
        else:
            parcelas_str = simpledialog.askstring("Multa", "Quantas parcelas?:", parent=janela)
            try:
                parcelas = int(parcelas_str) if parcelas_str else 1
            except ValueError:
                parcelas = 1

        if codigo_usuario in usuarios and valor and valor > 0:
            usuario = usuarios[codigo_usuario]
            multa_anterior = usuario["multa"]
            if codigo_usuario not in multas:
                multas[codigo_usuario] = {"pagas": [], "pendentes": []}
            
            pagamento_info = {
                "valor_pago": valor,
                "forma": pagar_agrdps if pagar_agrdps else "não informado",
                "parcelas": parcelas,
                "data": str(datetime.now().date())
            }
            multas[codigo_usuario]["pagas"].append(pagamento_info)

            pendentes_restantes = []
            valor_restante = valor
            for pendente in multas[codigo_usuario]["pendentes"]:
                if valor_restante <= 0:
                    pendentes_restantes.append(pendente)
                elif valor_restante >= pendente["valor"]:
                    valor_restante -= pendente["valor"]
                    pendente["status"] = "quitada"
                    multas[codigo_usuario]["pagas"].append(pendente)
                else:
                    pendente["valor"] -= valor_restante
                    valor_restante = 0
                    pendentes_restantes.append(pendente)
            multas[codigo_usuario]["pendentes"] = pendentes_restantes

            if valor >= multa_anterior:
                usuario["multa"] = 0
                troco = valor - multa_anterior
                _registrar_log("pagamento_multa", f"Usuário '{usuario['nome']}' quitou multa de R$ {multa_anterior:.2f} | Troco: R$ {troco:.2f} | Parcelas: {parcelas}")
                escrever(f"Multa quitada! Troco: R$ {troco:.2f}")
                messagebox.showinfo("Pagamento", f"Multa quitada!\nTroco: R$ {troco:.2f}", parent=janela)
            else:
                usuario["multa"] -= valor
                _registrar_log("pagamento_parcial_multa", f"Usuário '{usuario['nome']}' pagou R$ {valor:.2f} | Saldo restante: R$ {usuario['multa']:.2f} | Parcelas: {parcelas}")
                escrever(f"Pagamento parcial. Saldo restante: R$ {usuario['multa']:.2f}")
                messagebox.showinfo("Pagamento", f"Saldo restante: R$ {usuario['multa']:.2f}", parent=janela)
        else:
            messagebox.showerror("Erro", "Dados inválidos!", parent=janela)

    def adicionar_exemplar():
        codigo = simpledialog.askinteger("Exemplar", "Código do livro:", parent=janela)
        quantidade = simpledialog.askinteger("Exemplar", "Quantos exemplares?", parent=janela)
        if codigo in livros and quantidade and quantidade > 0:
            livros[codigo]["quantidade"] += quantidade
            livros[codigo]["disponivel"] += quantidade
            _registrar_log("adicionar_exemplar", f"Adicionados {quantidade} exemplares ao livro código {codigo}")
            escrever(f"{quantidade} exemplares adicionados ao livro {codigo}.")
            messagebox.showinfo("Exemplar", "Adicionado com sucesso!", parent=janela)
        else:
            messagebox.showerror("Erro", "Dados inválidos!", parent=janela)

    def buscar_por_autor():
        autor = simpledialog.askstring("Busca", "Nome do autor:", parent=janela)
        if not autor:
            return messagebox.showerror("Erro", "Digite um autor para buscar!", parent=janela)
        escrever(f"\n=== RESULTADOS PARA O AUTOR: {autor} ===")
        for l in livros.values():
            if autor.lower() in l["autor"].lower():
                escrever(f"Título: {l['titulo']} | Disp: {l['disponivel']}/{l['quantidade']}")

    def buscar_livro():
        titulo = simpledialog.askstring("Busca", "Título do livro:", parent=janela)
        if not titulo:
            return messagebox.showerror("Erro", "Digite um título para buscar!", parent=janela)
        escrever(f"\n=== RESULTADOS PARA O TÍTULO: {titulo} ===")
        for l in livros.values():
            if titulo.lower() in l["titulo"].lower():
                escrever(f"Código: {l['codigo']} | Título: {l['titulo']} | Disp: {l['disponivel']}")

    def consultar_multas():
        escrever("\n========== CONSULTA DE MULTAS ==========")
        total = sum(u["multa"] for u in usuarios.values())
        for u in usuarios.values():
            escrever(f"{u['nome']:25s} -> R$ {u['multa']:.2f}")
        escrever(f"TOTAL GERAL DE MULTAS: R$ {total:.2f}")

    def mostrar_historico():
        escrever("\n========== HISTÓRICO DE DEVOLUÇÕES ==========")
        for reg in historico:
            escrever(f"{reg['data']} | {reg['usuario']} | {reg['livro']} | Multa: R$ {reg['multa']:.2f}")

    def mostrar_relatorio():
        total_multas = sum(u["multa"] for u in usuarios.values())
        total_exemplares = sum(l["quantidade"] for l in livros.values())
        escrever(f"\n=== RELATÓRIO ===\nLivros cadastrados: {len(livros)}\nExemplares: {total_exemplares}\nUsuários: {len(usuarios)}\nEmpréstimos ativos: {len(emprestimos)}\nMultas: R$ {total_multas:.2f}\n=================")

    def salvar_relatorio_txt():
        total_multas = sum(u["multa"] for u in usuarios.values())
        total_exemplares = sum(l["quantidade"] for l in livros.values())
        pasta = obter_caminho_pasta()
        caminho_completo = os.path.join(pasta, "relatorio_biblioteca.txt")
        with open(caminho_completo, "w", encoding="utf-8") as f:
            f.write("=== RELATÓRIO DO SISTEMA DE BIBLIOTECA ===\n")
            f.write(f"Total de livros cadastrados: {len(livros)}\nExemplares: {total_exemplares}\nUsuarios: {len(usuarios)}\nMultas: R$ {total_multas:.2f}\n\n")
            f.write("--- LIVROS ---\n")
            for l in livros.values():
                f.write(f"[{l['codigo']}] {l['titulo']} - Disp: {l['disponivel']}/{l['quantidade']}\n")
            f.write("\n--- USUÁRIOS ---\n")
            for u in usuarios.values():
                f.write(f"[{u['codigo']}] {u['nome']} - Multa: R$ {u['multa']:.2f} | Categoria Favorita: {u.get('categoria_favorita','')} | Escritor Favorito: {u.get('escritor_favorito','')}\n")
            f.write("\n--- EMPRÉSTIMOS ATIVOS ---\n")
            for e in emprestimos:
                f.write(f"{e['usuario']} | {e['livro']} | Devolução: {e['data_devolucao']}\n")
            f.write("\n--- HISTÓRICO DE DEVOLUÇÕES ---\n")
            for reg in historico:
                f.write(f"{reg['data']} | {reg['usuario']} | {reg['livro']} | Multa: R$ {reg['multa']:.2f}\n")
            f.write("\n--- MULTAS PAGAS E PENDENTES ---\n")
            for cod_u, info_multa in multas.items():
                nome_u = usuarios[cod_u]["nome"] if cod_u in usuarios else str(cod_u)
                f.write(f"  Usuário: {nome_u}\n")
                f.write(f"    Pendentes: {len(info_multa['pendentes'])} | Pagas: {len(info_multa['pagas'])}\n")
            f.write("\n\n=== DADOS DO SISTEMA (NAO ALTERAR) ===\n")
            for l in livros.values():
                f.write(f"DADOS_LIVRO|{l['codigo']}|{l['titulo']}|{l['autor']}|{l['categoria']}|{l['quantidade']}|{l['paginas']}|{l['ano']}|{l['editora']}|{l['disponivel']}|{l.get('lingua_livro','')}|{l.get('estante','')}|{l.get('classificacao_indicativa','')}|{l.get('ano_lancamento','')}\n")
            for u in usuarios.values():
                f.write(f"DADOS_USUARIO|{u['codigo']}|{u['nome']}|{u['idade']}|{u['telefone']}|{u['email']}|{u['cidade']}|{u['cpf']}|{u['emprestimos']}|{u['multa']}|{u.get('categoria_favorita','')}|{u.get('classificacao_usuario','')}|{u.get('escritor_favorito','')}\n")
        _registrar_log("salvar_txt", f"Relatório TXT salvo em {caminho_completo}")
        escrever(f"Relatório e Dados salvos em:\n{caminho_completo}")
        messagebox.showinfo("Salvo", f"Salvo com sucesso na pasta:\n{pasta}", parent=janela)

    def salvar_logs_json():
        """Salva todos os dados completos do sistema em JSON, incluindo logs."""
        pasta = obter_caminho_pasta()
        caminho_json = os.path.join(pasta, "dados_biblioteca.json")
        dados_completos = {
            "meta": {
                "data_salvo": str(datetime.now()),
                "total_livros": len(livros),
                "total_usuarios": len(usuarios),
                "total_emprestimos": len(emprestimos),
                "total_logs": len(logs)
            },
            "livros": {str(k): v for k, v in livros.items()},
            "usuarios": {str(k): v for k, v in usuarios.items()},
            "multas": {
                str(k): {
                    "pagas": v["pagas"],
                    "pendentes": v["pendentes"]
                }
                for k, v in multas.items()
            },
            "emprestimos": emprestimos,
            "historico": historico,
            "logs": logs
        }
        with open(caminho_json, "w", encoding="utf-8") as f:
            json.dump(dados_completos, f, ensure_ascii=False, indent=4)
        _registrar_log("salvar_json", f"JSON salvo em {caminho_json}")
        escrever(f"=== LOGS E DADOS SALVOS EM JSON ===\nArquivo: {caminho_json}\nTotal de logs: {len(logs)}\nTotal de registros histórico: {len(historico)}\nTotal de empréstimos: {len(emprestimos)}\n===================================")
        messagebox.showinfo("JSON Salvo", f"Dados e logs salvos!\nArquivo: {caminho_json}", parent=janela)

    def carregar_logs_json():
        """Carrega todos os dados do JSON e exibe na tela."""
        pasta = obter_caminho_pasta()
        caminho_json = os.path.join(pasta, "dados_biblioteca.json")
        if not os.path.exists(caminho_json):
            messagebox.showwarning("Aviso", "Nenhum arquivo JSON encontrado para carregar!", parent=janela)
            return

        try:
            with open(caminho_json, "r", encoding="utf-8") as f:
                dados = json.load(f)

            livros.clear()
            for k, v in dados.get("livros", {}).items():
                livros[int(k)] = v

            usuarios.clear()
            for k, v in dados.get("usuarios", {}).items():
                usuarios[int(k)] = v

            multas.clear()
            for k, v in dados.get("multas", {}).items():
                multas[int(k)] = v

            emprestimos.clear()
            emprestimos.extend(dados.get("emprestimos", []))

            historico.clear()
            historico.extend(dados.get("historico", []))

            logs.clear()
            logs.extend(dados.get("logs", []))

            meta = dados.get("meta", {})
            escrever(f"\n=== DADOS CARREGADOS DO JSON ===")
            escrever(f"Salvo em: {meta.get('data_salvo', 'desconhecido')}")
            escrever(f"Livros: {len(livros)} | Usuários: {len(usuarios)} | Empréstimos: {len(emprestimos)}")
            escrever(f"Logs carregados: {len(logs)} | Histórico: {len(historico)}")
            escrever(f"\n--- ÚLTIMOS 5 LOGS ---")
            for log in logs[-5:]:
                escrever(f"[{log['timestamp']}] {log['acao']}: {log['detalhes']}")
            escrever(f"================================")
            messagebox.showinfo("Carregado", f"Dados carregados com sucesso!\nLivros: {len(livros)} | Usuários: {len(usuarios)}\nLogs: {len(logs)}", parent=janela)
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao carregar JSON:\n{e}", parent=janela)

    def verificar_sistema():
        escrever("\n=== VERIFICAÇÃO ===")
        escrever(f"Livros: {len(livros)} | Usuários: {len(usuarios)} | Empréstimos ativos: {len(emprestimos)}")
        escrever("Sistema operando normalmente!")

    def encerrar_sistema():
        if messagebox.askyesno("Encerrar", "Deseja encerrar? O relatório será salvo automaticamente.", parent=janela):
            salvar_relatorio_txt()
            salvar_logs_json()
            janela.destroy()

    def introducao():
        texto = """==================================================
BEM-VINDO AO SISTEMA DE BIBLIOTECA
==================================================
FUNCIONALIDADES:
1 - Cadastrar livros
2 - Cadastrar usuários
3 - Realizar empréstimos
4 - Devolver livros
5 - Pagar multas
6 - Adicionar mais exemplares
7 - Buscar Livro por Nome ou Autor
8 - Buscar livros
9 - Consultar multas
10 - Mostrar relatório
11 - Histórico do sistema
12 - Verificar sistema
13 - Salvar relatório TXT
14 - Limpar o console do sistema
15 - Salvar Logs JSON
16 - Carregar Logs JSON
=================================================="""
        messagebox.showinfo("Introdução", texto)

    acoes_botoes = [
        ("Cadastrar Livro", cadastrar_livro), ("Cadastrar Usuario", cadastrar_usuario),
        ("Emprestar Livro", emprestar_livro), ("Devolver Livro", devolver_livro),
        ("Pagar Multa", pagar_multa), ("Adicionar Exemplar", adicionar_exemplar),
        ("Buscar por Autor", buscar_por_autor), ("Buscar Livro", buscar_livro),
        ("Consultar Multas", consultar_multas), ("Mostrar Relatorio", mostrar_relatorio),
        ("Historico", mostrar_historico), ("Verificar Sistema", verificar_sistema),
        ("Salvar Relatorio TXT", salvar_relatorio_txt), ("Limpar Tela", limpar_tela),
        ("Salvar Logs JSON", salvar_logs_json), ("Carregar Logs JSON", carregar_logs_json)
    ]

    for i, (texto, comando) in enumerate(acoes_botoes):
        if texto == "Salvar Relatorio TXT":
            bg_color, fg_color = "#00b894", "white"
        elif texto == "Salvar Logs JSON":
            bg_color, fg_color = "#6c5ce7", "white"
        elif texto == "Carregar Logs JSON":
            bg_color, fg_color = "#0984e3", "white"
        else:
            bg_color, fg_color = "SystemButtonFace", "black"
        btn = tk.Button(frame, text=texto, width=22, height=2, bg=bg_color, fg=fg_color, command=comando)
        btn.grid(row=i//2, column=i%2, padx=8, pady=5)

    tk.Button(frame, text="ENCERRAR SISTEMA", width=49, height=2, bg="red", fg="white", font=("Arial", 10, "bold"), command=encerrar_sistema).grid(row=len(acoes_botoes)//2 + 1, column=0, columnspan=2, padx=8, pady=8)

    area = tk.Text(janela, width=145, height=12, font=("Consolas", 10))
    area.pack(pady=10)

    introducao()
    janela.protocol("WM_DELETE_WINDOW", encerrar_sistema)
    janela.mainloop()