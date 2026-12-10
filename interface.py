# ============================================================
# interface.py  •  A TELA do Cadastro de Alunos da Turma (front-end)
# Feita com CustomTkinter. Para instalar:
#     python -m pip install customtkinter
# É ESTE arquivo que você executa.
# ============================================================

import customtkinter as ctk
from tkinter import messagebox

import cadastro                         # o arquivo cadastro.py, na mesma pasta

# ---------- Aparência ----------
ctk.set_appearance_mode("light")        # "light", "dark" ou "system"
ctk.set_default_color_theme("green")    # verde, a cor do IFSC

COR_FUNDO = "#f3f5f7"
COR_CARTAO = "#ffffff"
COR_TEXTO = "#1f2933"
COR_SUAVE = "#6b7785"
CORES_MENSAGEM = {
    "[OK]": "#2e7d32",
    "[AVISO]": "#d97706",
    "[ERRO]": "#c62828",
}


# ============================================================
# FUNÇÕES DE APOIO DA TELA
# ============================================================

def ler_campos():
    # Devolve o que está digitado nos três campos
    return entrada_nome.get(), entrada_idade.get(), entrada_materia.get()


def preencher_campos(registro):
    limpar_campos()
    entrada_nome.insert(0, registro["nome"])
    entrada_idade.insert(0, str(registro["idade"]))
    entrada_materia.insert(0, registro["materia_preferida"])


def limpar_campos():
    entrada_nome.delete(0, "end")
    entrada_idade.delete(0, "end")
    entrada_materia.delete(0, "end")
    entrada_nome.focus()


def mostrar_mensagem(texto):
    # A cor depende do começo da mensagem: [OK], [AVISO] ou [ERRO]
    cor = COR_TEXTO
    for prefixo in CORES_MENSAGEM:
        if texto.startswith(prefixo):
            cor = CORES_MENSAGEM[prefixo]
    rotulo_mensagem.configure(text=texto, text_color=cor)


def desenhar_lista():
    # Apaga as linhas antigas e desenha uma linha para cada aluno
    for item in area_lista.winfo_children():
        item.destroy()

    alunos = cadastro.listar()
    rotulo_total.configure(text=f"Total de alunos: {cadastro.total()}")

    if len(alunos) == 0:
        ctk.CTkLabel(area_lista, text="A turma está vazia.",
                     text_color=COR_SUAVE).pack(pady=20)
        return

    # Cabeçalho da tabela
    cabecalho = ctk.CTkFrame(area_lista, fg_color="transparent")
    cabecalho.pack(fill="x", padx=4, pady=(0, 4))
    for coluna, chave in enumerate(cadastro.rotulos):
        cabecalho.grid_columnconfigure(coluna, weight=1, uniform="col")
        ctk.CTkLabel(cabecalho, text=cadastro.rotulos[chave].upper(),
                     font=ctk.CTkFont(size=11, weight="bold"),
                     text_color=COR_SUAVE, anchor="w").grid(row=0, column=coluna, sticky="w", padx=8)

    # Uma linha por aluno. Clicar na linha preenche o formulário.
    for registro in alunos:
        linha = ctk.CTkFrame(area_lista, fg_color=COR_FUNDO, corner_radius=10)
        linha.pack(fill="x", padx=4, pady=3)
        for coluna, chave in enumerate(cadastro.rotulos):
            linha.grid_columnconfigure(coluna, weight=1, uniform="col")
            texto = ctk.CTkLabel(linha, text=str(registro[chave]),
                                 text_color=COR_TEXTO, anchor="w")
            texto.grid(row=0, column=coluna, sticky="w", padx=8, pady=6)
            texto.bind("<Button-1>", lambda evento, r=registro: selecionar(r))
        linha.bind("<Button-1>", lambda evento, r=registro: selecionar(r))


def selecionar(registro):
    preencher_campos(registro)
    mostrar_mensagem(f"[OK] {registro['nome']} selecionado(a).")


# ============================================================
# AÇÕES DOS 5 BOTÕES  (cada uma chama uma função do cadastro.py)
# ============================================================

def botao_cadastrar():
    nome, idade, materia = ler_campos()
    mensagem = cadastro.cadastrar(nome, idade, materia)
    mostrar_mensagem(mensagem)
    if mensagem.startswith("[OK]"):
        limpar_campos()
        desenhar_lista()


def botao_consultar():
    nome, idade, materia = ler_campos()
    mensagem, registro = cadastro.consultar(nome)
    mostrar_mensagem(mensagem)
    if registro is not None:
        preencher_campos(registro)


def botao_atualizar():
    nome, idade, materia = ler_campos()
    mensagem = cadastro.atualizar(nome, idade, materia)
    mostrar_mensagem(mensagem)
    desenhar_lista()


def botao_excluir():
    nome, idade, materia = ler_campos()
    registro = cadastro.buscar(nome)
    if registro is not None:
        resposta = messagebox.askyesno(
            "Confirmar exclusão",
            f"Deseja mesmo excluir o aluno {registro['nome']}?")
        if not resposta:
            mostrar_mensagem("[AVISO] Exclusão cancelada.")
            return
    mensagem = cadastro.excluir(nome)
    mostrar_mensagem(mensagem)
    if mensagem.startswith("[OK]"):
        limpar_campos()
        desenhar_lista()


def botao_listar():
    desenhar_lista()
    mostrar_mensagem(f"[OK] Lista atualizada. Total de alunos: {cadastro.total()}")


# ============================================================
# MONTAGEM DA JANELA
# ============================================================

janela = ctk.CTk(fg_color=COR_FUNDO)
janela.title("Cadastro de Alunos da Turma")
janela.geometry("780x720")
janela.minsize(640, 620)
janela.grid_columnconfigure(0, weight=1)
janela.grid_rowconfigure(2, weight=1)

# ---------- Cabeçalho ----------
topo = ctk.CTkFrame(janela, fg_color="transparent")
topo.grid(row=0, column=0, sticky="ew", padx=24, pady=(20, 10))

ctk.CTkLabel(topo, text="Cadastro de Alunos da Turma",
             font=ctk.CTkFont(size=26, weight="bold"),
             text_color=COR_TEXTO).pack(anchor="w")
ctk.CTkLabel(topo, text="Cadastre cada aluno com nome, idade e matéria preferida",
             text_color=COR_SUAVE).pack(anchor="w")

# ---------- Cartão do formulário ----------
cartao_form = ctk.CTkFrame(janela, fg_color=COR_CARTAO, corner_radius=16)
cartao_form.grid(row=1, column=0, sticky="ew", padx=24, pady=8)
cartao_form.grid_columnconfigure(1, weight=1)

ctk.CTkLabel(cartao_form, text="Dados do aluno",
             font=ctk.CTkFont(size=16, weight="bold"),
             text_color=COR_TEXTO).grid(row=0, column=0, columnspan=2,
                                        sticky="w", padx=20, pady=(16, 10))

# Grade invisível: rótulo à esquerda, campo à direita
def criar_campo(linha, chave, exemplo):
    ctk.CTkLabel(cartao_form, text=cadastro.rotulos[chave],
                 text_color=COR_SUAVE).grid(row=linha, column=0, sticky="w",
                                            padx=(20, 12), pady=6)
    campo = ctk.CTkEntry(cartao_form, placeholder_text=exemplo,
                         height=38, corner_radius=10)
    campo.grid(row=linha, column=1, sticky="ew", padx=(0, 20), pady=6)
    return campo

entrada_nome = criar_campo(1, "nome", "Ex.: Ana Souza")
entrada_idade = criar_campo(2, "idade", "Ex.: 16")
entrada_materia = criar_campo(3, "materia_preferida", "Ex.: Programação")

# ---------- Botões ----------
area_botoes = ctk.CTkFrame(cartao_form, fg_color="transparent")
area_botoes.grid(row=4, column=0, columnspan=2, sticky="ew", padx=20, pady=(14, 4))
for coluna in range(5):
    area_botoes.grid_columnconfigure(coluna, weight=1)

estilo_secundario = {"fg_color": "#e8f5e9", "hover_color": "#c8e6c9",
                     "text_color": "#1b5e20"}

ctk.CTkButton(area_botoes, text="Cadastrar", height=38, corner_radius=19,
              command=botao_cadastrar).grid(row=0, column=0, padx=4, sticky="ew")
ctk.CTkButton(area_botoes, text="Consultar", height=38, corner_radius=19,
              command=botao_consultar, **estilo_secundario).grid(row=0, column=1, padx=4, sticky="ew")
ctk.CTkButton(area_botoes, text="Atualizar", height=38, corner_radius=19,
              command=botao_atualizar, **estilo_secundario).grid(row=0, column=2, padx=4, sticky="ew")
ctk.CTkButton(area_botoes, text="Excluir", height=38, corner_radius=19,
              command=botao_excluir, fg_color="#fdecea", hover_color="#f9d0cc",
              text_color="#c62828").grid(row=0, column=3, padx=4, sticky="ew")
ctk.CTkButton(area_botoes, text="Listar", height=38, corner_radius=19,
              command=botao_listar, **estilo_secundario).grid(row=0, column=4, padx=4, sticky="ew")

rotulo_mensagem = ctk.CTkLabel(cartao_form, text="", anchor="w",
                               font=ctk.CTkFont(weight="bold"))
rotulo_mensagem.grid(row=5, column=0, columnspan=2, sticky="ew", padx=20, pady=(6, 14))

# ---------- Cartão da lista ----------
cartao_lista = ctk.CTkFrame(janela, fg_color=COR_CARTAO, corner_radius=16)
cartao_lista.grid(row=2, column=0, sticky="nsew", padx=24, pady=(8, 24))
cartao_lista.grid_columnconfigure(0, weight=1)
cartao_lista.grid_rowconfigure(1, weight=1)

titulo_lista = ctk.CTkFrame(cartao_lista, fg_color="transparent")
titulo_lista.grid(row=0, column=0, sticky="ew", padx=20, pady=(16, 6))
ctk.CTkLabel(titulo_lista, text="Alunos da turma",
             font=ctk.CTkFont(size=16, weight="bold"),
             text_color=COR_TEXTO).pack(side="left")
rotulo_total = ctk.CTkLabel(titulo_lista, text="", text_color=COR_SUAVE)
rotulo_total.pack(side="right")

area_lista = ctk.CTkScrollableFrame(cartao_lista, fg_color="transparent")
area_lista.grid(row=1, column=0, sticky="nsew", padx=12, pady=(0, 12))

# ---------- Início do programa ----------
cadastro.carregar_arquivo()             # lê o turma.json, se existir
desenhar_lista()
entrada_nome.focus()
janela.mainloop()
