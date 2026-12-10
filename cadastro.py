# ============================================================
# cadastro.py  •  A LÓGICA do Cadastro de Alunos da Turma (back-end)
# Cadastrar, Consultar, Atualizar, Excluir e Listar
# Cada aluno é um dicionário; a turma é uma lista de dicionários
# ============================================================
# ATIVIDADE
#   A tela (interface.py) já está pronta e chama as funções deste
#   arquivo. Sua tarefa é completar as 5 FUNÇÕES DA PARTE 2.
#   Procure os blocos marcados com  >>> COMPLETE AQUI <<<
#
#   Diferença para a versão com menu:
#   Aqui as funções NÃO usam input() nem print().
#   Elas RECEBEM os dados por parâmetros e DEVOLVEM o resultado
#   com return. Quem lê e mostra na tela é o arquivo interface.py.
#
#   Padrão das mensagens devolvidas:
#     Sucesso:  "[OK] ..."
#     Erro:     "[ERRO] ..."
#     Aviso:    "[AVISO] ..."
#
#   Para testar: execute o arquivo interface.py
# ============================================================

import json
import os

# Nomes bonitos para exibir cada chave do dicionário do aluno
rotulos = {
    "nome": "Nome",
    "idade": "Idade",
    "materia_preferida": "Matéria preferida",
}

turma = []                              # lista de dicionários

# O arquivo turma.json fica na mesma pasta deste programa
PASTA = os.path.dirname(os.path.abspath(__file__))
ARQUIVO = os.path.join(PASTA, "turma.json")


# ============================================================
# PARTE 1: FUNÇÕES PRONTAS (use, mas não precisa alterar)
# ============================================================

def carregar_arquivo():
    # Lê o arquivo turma.json (se existir) e coloca os alunos na lista
    if os.path.exists(ARQUIVO):
        with open(ARQUIVO, "r", encoding="utf-8") as arquivo:
            dados = json.load(arquivo)
        turma.clear()
        turma.extend(dados)


def salvar_arquivo():
    # Grava a lista inteira no arquivo turma.json
    with open(ARQUIVO, "w", encoding="utf-8") as arquivo:
        json.dump(turma, arquivo, ensure_ascii=False, indent=4)


def buscar(nome):
    # Procura o aluno pelo nome, ignorando maiúsculas e minúsculas.
    # Devolve o registro (dicionário) do aluno ou None se não encontrar.
    for registro in turma:
        if registro["nome"].lower() == nome.strip().lower():
            return registro
    return None


def idade_valida(idade):
    # A idade chega da tela como texto. Ela é válida se tiver só dígitos.
    return idade.strip().isdigit()


def total():
    return len(turma)


# ============================================================
# PARTE 2: COMPLETE AS 5 FUNÇÕES ABAIXO
# As validações já estão prontas. Você escreve a parte que
# trabalha com a LISTA turma e com o DICIONÁRIO de cada aluno.
# ============================================================

# ------------------------------------------------------------
# 1. CADASTRAR
# ------------------------------------------------------------
def cadastrar(nome, idade, materia_preferida):
    nome = nome.strip()
    if nome == "":
        return "[ERRO] Digite o nome do aluno."
    if buscar(nome) is not None:
        return f"[AVISO] O aluno {nome} já está cadastrado."
    if not idade_valida(idade):
        return "[ERRO] A idade precisa ser um número inteiro."
    
    registro = {"nome": nome, 
                "idade": int(idade), 
                "materia_preferida": materia_preferida.strip()}
    
    turma.append(registro)
    
    salvar_arquivo()
    
    return f"[OK] O aluno {nome} foi cadastrado."
   

# ------------------------------------------------------------
# 2. CONSULTAR
# Devolve DUAS coisas: a mensagem e o registro encontrado (ou None)
# ------------------------------------------------------------
def consultar(nome):
    if nome.strip() == "":
        return "[ERRO] Digite o nome do aluno para consultar.", None
    registro = buscar(nome)
    if registro is None:
        return f"[AVISO] O aluno {nome} não está cadastrado.", None
    def consultar(nome):
    if nome.strip() == "":
        return "[ERRO] Digite o nome do aluno para consultar.", None

    registro = buscar(nome)

    if registro is None:
        return f"[AVISO] O aluno {nome} não está cadastrado.", None

    partes = []

    for chave, valor in registro.items():
        
        partes.append(f"{rotulos[chave]}: {valor}")

    return "[OK] " + " | ".join(partes), registro



# ------------------------------------------------------------
# 3. ATUALIZAR
# ------------------------------------------------------------
def atualizar(nome, idade, materia_preferida):
    if nome.strip() == "":
        return "[ERRO] Digite o nome do aluno que será atualizado."

    registro = buscar(nome)

    if registro is None:
        return f"[AVISO] O aluno {nome} não está cadastrado."

    alteracoes = []

    if idade.strip() != "":
        if not idade_valida(idade):
            return "[ERRO] A idade precisa ser um número inteiro."

        # Atualizar idade
        if int(idade) != registro["idade"]:
            valor_antigo = registro["idade"]
            valor_novo = int(idade)

            alteracoes.append(
                f"idade de {valor_antigo} para {valor_novo}"
            )

            registro["idade"] = valor_novo

    if materia_preferida.strip() != "":

        # Atualizar matéria preferida
        if materia_preferida.strip() != registro["materia_preferida"]:
            valor_antigo = registro["materia_preferida"]
            valor_novo = materia_preferida.strip()

            alteracoes.append(
                f"matéria preferida de {valor_antigo} para {valor_novo}"
            )

            registro["materia_preferida"] = valor_novo

    if len(alteracoes) == 0:
        return f"[AVISO] Nenhum dado de {registro['nome']} foi alterado."

    salvar_arquivo()

    return f"[OK] {registro['nome']}: " + ", ".join(alteracoes) + "."


# ------------------------------------------------------------
# 4. EXCLUIR
# ------------------------------------------------------------
def excluir(nome):
    if nome.strip() == "":
        return "[ERRO] Digite o nome do aluno para excluir."

    registro = buscar(nome)

    if registro is None:
        return f"[AVISO] O aluno {nome} não está cadastrado."

    # Remove o aluno da lista turma
    turma.remove(registro)

    # Salva as alterações
    salvar_arquivo()

    # Retorna a mensagem de confirmação
    return f"[OK] O aluno {registro['nome']} foi excluído."


# ------------------------------------------------------------
# 5. LISTAR
# ------------------------------------------------------------
def listar():

    # Cria uma lista vazia
    alunos = []

    # Percorre todos os registros da turma
    for registro in turma:
        alunos.append(registro)

    # Devolve a lista com todos os alunos
    return alunos
