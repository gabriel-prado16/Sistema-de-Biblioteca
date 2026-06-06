# Sistema de Biblioteca

Um sistema de biblioteca completo feito inteiramente em Python, com as funções de:  

*1 - Cadastrar livros\
2 - Cadastrar usuários\
3 - Realizar empréstimos\
4 - Devolver livros\
5 - Pagar multas\
6 - Adicionar mais exemplares\
7 - Buscar Livro por Nome ou Autor\
8 - Buscar livros\
9 - Consultar multas\
10 - Mostrar relatório\
11 - Histórico do sistema\
12 - Verificar sistema\
13 - Salvar relatório TXT\
14 - Limpar o console do sistema\
15 - Salvar Logs JSON\
16 - Carregar Logs JSON .*

Nele há um sistema de multas, no qual ao usuário emprestar um livro, gera-se uma data de 1 Mês após o emprestimo (exemplo: emprestei o livro dia 20/06, tenho que devolver dia 20/07) e a cada dia após a data de emprestimo ter acabado, se soma 2 reais de multa (usando o mesmo exemplo, se eu devolvesse dia 22 inves de 20 eu pagaria 4 reais de multa.)
# Conceitos de Programação Aplicados

Durante o desenvolvimento do projeto foram aplicados diversos conceitos estudados na disciplina.

## Entrada de Dados

O sistema utiliza dois métodos diferentes de entrada de dados:

### Login

O módulo de login foi desenvolvido utilizando a função nativa input() do Python, permitindo que o usuário realize cadastro e autenticação por meio do terminal.

### Sistema Principal

Após o login, todas as entradas de dados passam a ser realizadas por meio da interface gráfica construída com Tkinter.

Foram utilizadas caixas de diálogo (pop-ups) através das funções:

* simpledialog.askstring()
* simpledialog.askinteger()
* simpledialog.askfloat()

Essas funções permitem que o usuário forneça informações de forma interativa através da interface gráfica.

---

## Estruturas de Dados

### Dicionários

O sistema utiliza três dicionários principais para armazenamento de informações:

python
livros = {}
usuarios = {}
multas = {}


Finalidades:

* livros: armazena todos os livros cadastrados.
* usuarios: armazena todos os usuários cadastrados.
* multas: armazena multas pagas e pendentes.

### Listas

O sistema também utiliza listas para armazenamento dinâmico de informações.

python
emprestimos = []
historico = []
logs = []


Finalidades:

* emprestimos: registra empréstimos ativos.
* historico: registra devoluções realizadas.
* logs: registra ações executadas no sistema.

---

## Modularização

O projeto foi dividido em múltiplos arquivos para separar responsabilidades e facilitar a manutenção do código.

Arquivos principais:

* main.py
* login_sistema.py
* app_biblioteca.py
* funcoes_dados.py
* dados_usuario.py

Essa organização permite melhor reutilização e manutenção das funções desenvolvidas.

---

## Persistência de Dados

O sistema realiza armazenamento permanente das informações utilizando arquivos.

### Arquivos JSON

Utilizados para armazenar:

* Dados de login
* Dados do sistema
* Logs

Arquivos gerados:

text
usuarios.json
dados_biblioteca.json


## Armazenamento e Persistência de Dados

O sistema possui mecanismos de persistência para garantir que as informações não sejam perdidas após o encerramento da aplicação.

Ao salvar os dados, o programa cria automaticamente uma pasta chamada *Sistema_Biblioteca* na Área de Trabalho do usuário. Dentro dessa pasta são armazenados os arquivos utilizados pelo sistema, como relatórios e backups dos dados.

Estrutura gerada:

text
Área de Trabalho/
└── Sistema_Biblioteca/
    ├── relatorio_biblioteca.txt
    ├── dados_biblioteca.json
    └── usuarios.json


### Armazenamento em JSON

O formato JSON é utilizado para armazenar os dados estruturados do sistema, como livros, usuários, empréstimos, multas e códigos.

Nesse formato, as informações são organizadas através de pares de chave e valor, facilitando a leitura e recuperação dos dados pelo programa.

Exemplo:

json
{
    "codigo": 1001,
    "nome": "João Silva",
    "emprestimos": 2,
    "multa": 0
}


### Armazenamento em TXT

O sistema também gera um relatório em formato TXT contendo informações do sistema e uma cópia dos dados cadastrados.

Para armazenar essas informações de maneira organizada, é utilizado o caractere *|* (pipe) como separador de campos. Esse método é conhecido como arquivo de texto delimitado por caracteres (delimiter-separated values).

Exemplo:

text
DADOS_USUARIO|1001|João Silva|20|41999999999|joao@email.com|Curitiba|12345678900|2|0


Nesse exemplo, cada informação é separada pelo caractere "|" e posteriormente pode ser dividida pelo programa utilizando o método split("|"), permitindo reconstruir os dados originais.

Essa abordagem foi utilizada para facilitar a leitura, escrita e recuperação das informações armazenadas pelo sistema.


### Arquivos TXT

Utilizados para geração de relatórios do sistema.

Arquivo gerado:

text
relatorio_biblioteca.txt


Dessa forma, os dados permanecem disponíveis mesmo após o encerramento da aplicação.

---

## Interface Gráfica

A interface foi desenvolvida utilizando a biblioteca Tkinter.

Elementos utilizados:

* Janela principal (Tk)
* Botões (Button)
* Área de texto (Text)
* Caixas de mensagem (messagebox)
* Caixas de entrada (simpledialog)

A interface permite que o usuário execute todas as funcionalidades do sistema sem a necessidade de utilizar comandos diretamente no terminal, sendo ele apenas utilizado para o login.

Feito por: Gabriel Do Prado, João Vitor Taverna Bueno, Yves Pereira Dos Santos e Gustavo Gabriel dos Santos Oliveira.
