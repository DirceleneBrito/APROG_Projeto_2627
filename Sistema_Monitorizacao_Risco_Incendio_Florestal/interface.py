"""
Interface gráfica do Sistema de Monitorização do Risco de Incêndios Florestais.

Este ficheiro utiliza Tkinter para chamar as funções existentes nos módulos
da pasta funcoes/. Os algoritmos do projeto não são reimplementados aqui.
"""

import tkinter as tk
from tkinter import ttk, filedialog, messagebox, simpledialog
from tkinter.scrolledtext import ScrolledText
from pathlib import Path
from contextlib import redirect_stdout
from io import StringIO
from unittest.mock import patch
import builtins

# ============================================================
# IMPORTAÇÃO DAS FUNÇÕES JÁ DESENVOLVIDAS NO PROJETO
# ============================================================

from funcoes.ficheiros import Load, evolucao_varios_dias
from funcoes.matriz import (
    mostrar_matriz,
    criar_mapa_risco,
    ajustar_matriz,
    classificar_valor,
)
from funcoes.estatisticas import calcular_estatisticas
from funcoes.faixas import firebreak_candidates, equipas_combate
from funcoes.analise import localizar_torre, encontrar_grupos
from funcoes.incendio import propagar_um_passo, simular_incendio, testar_faixa
from funcoes.percursos import encontrar_caminho, encontrar_rota_evacuacao
from funcoes.relatorio import escrever_relatorio


# ============================================================
# ESTADO DA APLICAÇÃO
# ============================================================

# Este dicionário guarda os dados da região e o estado da simulação.
# É partilhado pelas várias funcionalidades da interface.
estado = {
    "regiao": None,
    "data": None,
    "hora": None,
    "matriz": None,
    "ficheiro": None,
    "a_arder": [],
    "ignicao": None,
    "vento": None,
}


# ============================================================
# JANELA PRINCIPAL
# ============================================================

janela = tk.Tk()
janela.title("Sistema de Monitorização do Risco de Incêndios")
janela.geometry("1180x760")
janela.minsize(950, 620)
janela.configure(bg="#ffffff")

# Cores utilizadas na interface.
COR_FUNDO = "#ffffff"
COR_MENU = "#eef1f5"
COR_TITULO = "#8e92a5"
COR_TEXTO = "#263238"
COR_DESTAQUE = "#365b4a"
COR_BORDA = "#d8dee5"

# Configurar o aspeto dos componentes ttk.
estilo = ttk.Style()
try:
    estilo.theme_use("clam")
except tk.TclError:
    pass

estilo.configure(
    "Menu.TButton",
    font=("Arial", 10),
    padding=(10, 9),
    anchor="w",
)
estilo.configure(
    "Acao.TButton",
    font=("Arial", 10, "bold"),
    padding=(10, 7),
)
estilo.configure(
    "Titulo.TLabel",
    font=("Arial", 19, "bold"),
    foreground=COR_TITULO,
    background=COR_FUNDO,
)


# ============================================================
# ESTRUTURA VISUAL: MENU LATERAL E ÁREA DE CONTEÚDOS
# ============================================================

# O painel principal contém o menu à esquerda e os resultados à direita.
estrutura = tk.Frame(janela, bg=COR_FUNDO)
estrutura.pack(fill="both", expand=True)

menu_lateral = tk.Frame(estrutura, bg=COR_MENU, width=245)
menu_lateral.pack(side="left", fill="y")
menu_lateral.pack_propagate(False)

area_principal = tk.Frame(estrutura, bg=COR_FUNDO)
area_principal.pack(side="right", fill="both", expand=True)

# Título e informação da região na parte superior do menu.
tk.Label(
    menu_lateral,
    text="MONITORIZAÇÃO\nDE INCÊNDIOS",
    font=("Arial", 15, "bold"),
    bg=COR_MENU,
    fg=COR_DESTAQUE,
    justify="left",
).pack(anchor="w", padx=18, pady=(22, 8))

estado_label = tk.Label(
    menu_lateral,
    text="Nenhum ficheiro carregado",
    font=("Arial", 9),
    bg=COR_MENU,
    fg="#59636e",
    wraplength=205,
    justify="left",
)
estado_label.pack(anchor="w", padx=18, pady=(0, 15))

# Título da área principal.
titulo = ttk.Label(
    area_principal,
    text="Bem Vindo/a\nSistema de Monitorização do Risco de Incêndios",
    style="Titulo.TLabel",
    justify="left",
)
titulo.pack(anchor="w", padx=25, pady=(22, 15))

# Área de texto com barra de deslocamento para apresentar resultados.
resultados = ScrolledText(
    area_principal,
    wrap="none",
    font=("Consolas", 11),
    bg="#fbfcfd",
    fg=COR_TEXTO,
    relief="solid",
    borderwidth=1,
    padx=12,
    pady=12,
)
resultados.pack(fill="both", expand=True, padx=25, pady=(0, 12))
resultados.configure(state="disabled")

# Rodapé para apresentar mensagens curtas.
barra_estado = tk.Label(
    area_principal,
    text="Selecione uma funcionalidade no menu.",
    anchor="w",
    bg=COR_FUNDO,
    fg="#65717c",
    font=("Arial", 9),
)
barra_estado.pack(fill="x", padx=25, pady=(0, 12))


# ============================================================
# FUNÇÕES AUXILIARES DA INTERFACE
# ============================================================

def apresentar_texto(texto, limpar=True):
    """Apresenta texto na área de resultados."""
    resultados.configure(state="normal")

    if limpar:
        resultados.delete("1.0", tk.END)

    resultados.insert(tk.END, str(texto))
    resultados.configure(state="disabled")
    resultados.see(tk.END)


def apresentar_matriz(matriz, mapa_risco=False, posicoes_arder=None):
    """Apresenta a matriz ou o mapa de risco numa grelha de texto."""
    if mapa_risco:
        dados = criar_mapa_risco(matriz)
        titulo_local = "MAPA DE RISCO\n\n"
    else:
        dados = matriz
        titulo_local = "MATRIZ CARREGADA\n\n"

    # Converter a matriz para texto alinhado, sem alterar a matriz original.
    linhas_texto = []
    for linha in dados:
        elementos = []
        for valor in linha:
            if mapa_risco:
                elementos.append(str(valor).rjust(3))
            elif valor == -1:
                elementos.append("--".rjust(4))
            else:
                elementos.append(str(valor).rjust(4))
        linhas_texto.append(" ".join(elementos))

    # Acrescentar as coordenadas das células em combustão, quando aplicável.
    texto = titulo_local + "\n".join(linhas_texto)

    if posicoes_arder:
        texto += "\n\nCélulas em combustão: " + ", ".join(
            str(posicao) for posicao in posicoes_arder
        )

    apresentar_texto(texto)


def exigir_matriz():
    """Verifica se existe uma matriz carregada."""
    if estado["matriz"] is None:
        messagebox.showwarning(
            "Dados em falta",
            "É necessário carregar primeiro um ficheiro.",
        )
        return False
    return True


def atualizar_estado_ficheiro():
    """Atualiza a informação do ficheiro no menu lateral."""
    if estado["matriz"] is None:
        estado_label.config(text="Nenhum ficheiro carregado")
    else:
        estado_label.config(
            text=(
                f"Região: {estado['regiao']}\n"
                f"Data: {estado['data']}  Hora: {estado['hora']}\n"
                f"Dimensão: {len(estado['matriz'])} x "
                f"{len(estado['matriz'][0]) if estado['matriz'] else 0}"
            )
        )


def capturar_saida(funcao, *args, **kwargs):
    """Executa uma função antiga que usa print() e captura o texto produzido."""
    memoria = StringIO()
    with redirect_stdout(memoria):
        resultado = funcao(*args, **kwargs)
    return resultado, memoria.getvalue()


def pedir_coordenada(texto, limite):
    """Pede uma coordenada inteira e verifica se está dentro dos limites."""
    if limite <= 0:
        messagebox.showwarning(
            "Matriz sem dimensões",
            "Não existem posições disponíveis para selecionar."
        )
        return None

    valor = simpledialog.askinteger(
        "Introduzir coordenada",
        texto,
        parent=janela,
        minvalue=0,
        maxvalue=limite - 1,
    )
    return valor


def formatar_estatisticas(dados):
    """Converte o dicionário de estatísticas num texto legível."""
    percentagens = dados["percentagens"]
    linhas = [
        "ESTATÍSTICAS DO RISCO",
        "",
        f"L (Baixo):          {percentagens['L']:.2f}%",
        f"M (Moderado):       {percentagens['M']:.2f}%",
        f"H (Elevado):        {percentagens['H']:.2f}%",
        f"V (Muito elevado):   {percentagens['V']:.2f}%",
        f"X (Máximo):          {percentagens['X']:.2f}%",
        "",
    ]

    if dados["media"] is None:
        linhas.extend([
            "Média das células combustíveis: N/A",
            "Valor máximo: N/A",
        ])
    else:
        linhas.extend([
            f"Média das células combustíveis: {dados['media']:.2f}",
            f"Valor máximo: {dados['maximo']} "
            f"na posição {dados['posicao_maximo']}",
        ])

    return "\n".join(linhas)


# ============================================================
# TAREFA 1 - CARREGAR FICHEIRO
# ============================================================

def carregar_ficheiro():
    """Abre uma janela para selecionar e carregar um ficheiro .txt."""
    caminho = filedialog.askopenfilename(
        title="Selecionar ficheiro de medições",
        initialdir=str(Path(__file__).resolve().parent / "dados"),
        filetypes=[("Ficheiros de texto", "*.txt"), ("Todos os ficheiros", "*.*")],
    )

    # Se o utilizador fechar a janela sem escolher um ficheiro, não fazer nada.
    if not caminho:
        return

    # Capturar as mensagens de validação da função Load().
    try:
        dados, mensagens = capturar_saida(Load, caminho)
    except (OSError, ValueError) as erro:
        messagebox.showerror("Erro ao carregar", str(erro))
        return

    if dados is None:
        apresentar_texto(mensagens or "Não foi possível carregar o ficheiro.")
        messagebox.showerror(
            "Ficheiro inválido",
            mensagens.strip() or "O ficheiro não foi carregado.",
        )
        return

    # Atualizar o estado apenas quando o ficheiro é válido.
    estado["regiao"], estado["data"], estado["hora"], estado["matriz"] = dados
    estado["ficheiro"] = caminho

    # Um novo ficheiro reinicia os dados da simulação anterior.
    estado["a_arder"] = []
    estado["ignicao"] = None
    estado["vento"] = None

    atualizar_estado_ficheiro()
    apresentar_texto(
        f"Ficheiro carregado com sucesso!\n\n"
        f"Região: {estado['regiao']}\n"
        f"Data: {estado['data']}\n"
        f"Hora: {estado['hora']}\n"
        f"Dimensão: {len(estado['matriz'])} x "
        f"{len(estado['matriz'][0]) if estado['matriz'] else 0}\n\n"
        f"Localização: {caminho}"
    )
    barra_estado.config(text="Ficheiro carregado com sucesso.")


# ============================================================
# TAREFAS 2 E 3 - CONSULTAR MATRIZ E MAPA DE RISCO
# ============================================================

def consultar_matriz():
    """Apresenta a matriz numérica carregada."""
    if exigir_matriz():
        apresentar_matriz(estado["matriz"])


def consultar_mapa_risco():
    """Apresenta a matriz convertida nos símbolos dos níveis de risco."""
    if exigir_matriz():
        apresentar_matriz(estado["matriz"], mapa_risco=True)


# ============================================================
# TAREFA 4 - AJUSTE METEOROLÓGICO
# ============================================================

def ajustar_risco():
    """Pede a percentagem de ajuste e atualiza a matriz atual."""
    if not exigir_matriz():
        return

    percentagem = simpledialog.askfloat(
        "Ajuste meteorológico",
        "Introduza a percentagem de ajuste (pode ser positiva ou negativa):",
        parent=janela,
    )
    if percentagem is None:
        return

    # A função do projeto devolve uma nova matriz e preserva a original.
    estado["matriz"] = ajustar_matriz(estado["matriz"], percentagem)
    estado["a_arder"] = []
    estado["ignicao"] = None

    atualizar_estado_ficheiro()
    apresentar_texto(
        f"Ajuste meteorológico de {percentagem}% aplicado.\n\n"
        "Matriz atualizada:\n"
        + "\n".join(
            " ".join("--" if valor == -1 else str(valor) for valor in linha)
            for linha in estado["matriz"]
        )
    )
    barra_estado.config(text="A matriz foi atualizada.")


# ============================================================
# TAREFA 5 - ESTATÍSTICAS
# ============================================================

def calcular_estatisticas_interface():
    """Calcula e apresenta as estatísticas da matriz atual."""
    if not exigir_matriz():
        return

    dados = calcular_estatisticas(estado["matriz"])
    apresentar_texto(formatar_estatisticas(dados))


# ============================================================
# TAREFA 6 - CANDIDATAS A FAIXAS DE CONTENÇÃO
# ============================================================

def consultar_faixas_candidatas():
    """Executa a análise de faixas e apresenta o texto produzido."""
    if not exigir_matriz():
        return

    _, texto = capturar_saida(firebreak_candidates, estado["matriz"])
    apresentar_texto("CANDIDATAS A FAIXAS DE CONTENÇÃO\n\n" + texto)


# ============================================================
# TAREFA 7 - LOCALIZAÇÃO DA TORRE DE VIGILÂNCIA
# ============================================================

def localizar_torre_interface():
    """Pede K e apresenta a melhor posição para a torre."""
    if not exigir_matriz():
        return

    linhas = len(estado["matriz"])
    colunas = len(estado["matriz"][0]) if linhas else 0
    if not linhas or not colunas:
        messagebox.showwarning("Matriz vazia", "A matriz não tem células.")
        return

    maximo = min(linhas, colunas)
    k = simpledialog.askinteger(
        "Torre de vigilância",
        f"Introduza K (ímpar, entre 1 e {maximo}):",
        parent=janela,
        minvalue=1,
        maxvalue=maximo,
    )
    if k is None:
        return

    if k % 2 == 0:
        messagebox.showerror("K inválido", "K tem de ser um número ímpar.")
        return

    posicao, media = localizar_torre(estado["matriz"], k)

    if posicao is None:
        apresentar_texto("Não existe uma localização adequada para a torre.")
    else:
        apresentar_texto(
            "LOCALIZAÇÃO DA TORRE DE VIGILÂNCIA\n\n"
            f"Posição: {posicao}\n"
            f"Média da janela: {media:.2f}\n"
            f"Dimensão da janela: {k} x {k}"
        )


# ============================================================
# TAREFA 8 - PROPAGAÇÃO DO INCÊNDIO, UM PASSO DE CADA VEZ
# ============================================================

def propagar_um_passo_interface():
    """Inicia ou avança um passo da propagação do incêndio."""
    if not exigir_matriz():
        return

    matriz = estado["matriz"]

    # Na primeira utilização, pedir as coordenadas da ignição e o vento.
    if not estado["a_arder"]:
        linha = pedir_coordenada("Linha da ignição:", len(matriz))
        if linha is None:
            return

        coluna = pedir_coordenada(
            "Coluna da ignição:",
            len(matriz[linha]),
        )
        if coluna is None:
            return

        nivel = classificar_valor(matriz[linha][coluna])
        if nivel in (".", "L"):
            messagebox.showerror(
                "Ignição inválida",
                "A ignição tem de estar numa célula de nível M, H, V ou X.",
            )
            return

        vento = simpledialog.askstring(
            "Direção do vento",
            "Introduza a direção do vento: N, S, E ou W",
            parent=janela,
        )
        if vento is None:
            return

        vento = vento.strip().upper()
        if vento not in ("N", "S", "E", "W"):
            messagebox.showerror("Vento inválido", "Utilize N, S, E ou W.")
            return

        estado["ignicao"] = (linha, coluna)
        estado["vento"] = vento
        estado["a_arder"] = [(linha, coluna)]

    try:
        anterior = list(estado["a_arder"])
        novo_estado = propagar_um_passo(
            matriz,
            anterior,
            estado["vento"],
        )
    except ValueError as erro:
        messagebox.showerror("Erro na propagação", str(erro))
        return

    estado["a_arder"] = novo_estado

    mapa = criar_mapa_risco(matriz)
    for linha, coluna in estado["a_arder"]:
        mapa[linha][coluna] = "*"

    texto_mapa = "\n".join(" ".join(linha) for linha in mapa)
    apresentar_texto(
        "PROPAGAÇÃO DO INCÊNDIO\n\n"
        f"Ignição inicial: {estado['ignicao']}\n"
        f"Vento: {estado['vento']}\n"
        f"Células em combustão: {len(estado['a_arder'])}\n\n"
        f"{texto_mapa}\n\n"
        "Clique novamente em 'Propagar 1 passo' para avançar a simulação."
    )
    barra_estado.config(text="Passo de propagação executado.")


def reiniciar_propagacao():
    """Limpa o estado da propagação por passos."""
    estado["a_arder"] = []
    estado["ignicao"] = None
    estado["vento"] = None
    apresentar_texto("A propagação foi reiniciada. Pode escolher uma nova ignição.")
    barra_estado.config(text="Simulação por passos reiniciada.")


# ============================================================
# TAREFA 9 - SIMULAÇÃO COMPLETA DO INCÊNDIO
# ============================================================

def simular_incendio_interface():
    """Executa a simulação completa e apresenta o mapa final."""
    if not exigir_matriz():
        return

    matriz = estado["matriz"]
    linha = pedir_coordenada("Linha da ignição:", len(matriz))
    if linha is None:
        return

    coluna = pedir_coordenada("Coluna da ignição:", len(matriz[linha]))
    if coluna is None:
        return

    vento = simpledialog.askstring(
        "Direção do vento",
        "Introduza a direção do vento: N, S, E ou W",
        parent=janela,
    )
    if vento is None:
        return

    try:
        texto = simular_incendio(
            matriz,
            (linha, coluna),
            vento.strip().upper(),
        )
    except (ValueError, TypeError) as erro:
        messagebox.showerror("Erro na simulação", str(erro))
        return

    apresentar_texto("SIMULAÇÃO COMPLETA DO INCÊNDIO\n\n" + texto)


# ============================================================
# TAREFA 10 - EVOLUÇÃO DAS MEDIÇÕES
# ============================================================

def analisar_evolucao():
    """Seleciona uma pasta e apresenta a evolução das medições nela existentes."""
    pasta = filedialog.askdirectory(
        title="Selecionar a pasta que contém as medições",
        initialdir=str(Path(__file__).resolve().parent / "dados"),
    )
    if not pasta:
        return

    try:
        _, texto = capturar_saida(evolucao_varios_dias, pasta)
    except (OSError, ValueError) as erro:
        messagebox.showerror("Erro na análise", str(erro))
        return

    apresentar_texto("EVOLUÇÃO DAS MEDIÇÕES\n\n" + (texto or "A análise terminou sem mensagens."))


# ============================================================
# TAREFA 11 - PERCURSO DE EVACUAÇÃO
# ============================================================

def percurso_evacuacao_interface():
    """Pede a posição da aldeia e apresenta a rota de evacuação da tarefa 11."""
    if not exigir_matriz():
        return

    matriz = estado["matriz"]
    if not matriz or not matriz[0]:
        messagebox.showwarning("Matriz vazia", "A matriz não tem células.")
        return

    # Pedir a posição inicial da aldeia.
    linha = pedir_coordenada("Linha da aldeia:", len(matriz))
    if linha is None:
        return

    coluna = pedir_coordenada(
        "Coluna da aldeia:",
        len(matriz[linha]),
    )
    if coluna is None:
        return

    # Utilizar a função já implementada no módulo percursos.py.
    resultado = encontrar_rota_evacuacao(matriz, (linha, coluna))

    if resultado is None:
        apresentar_texto(
            "PERCURSO DE EVACUAÇÃO\n\n"
            "Não foi encontrada uma rota de evacuação segura."
        )
        return

    rota, passos = resultado
    texto_rota = " -> ".join(
        f"({r}, {c})" for r, c in rota
    )

    apresentar_texto(
        "PERCURSO DE EVACUAÇÃO MAIS CURTO\n\n"
        f"Posição inicial da aldeia: ({linha}, {coluna})\n"
        f"Número de passos: {passos}\n\n"
        f"Rota de evacuação:\n{texto_rota}"
    )


# ============================================================
# TAREFA 12 - GRUPOS DE COMBUSTÍVEL
# ============================================================

def consultar_grupos():
    """Pede o nível limite e apresenta os grupos encontrados."""
    if not exigir_matriz():
        return

    nivel = simpledialog.askstring(
        "Grupos de combustível",
        "Introduza o nível limite: L, M, H, V ou X",
        parent=janela,
    )
    if nivel is None:
        return

    nivel = nivel.strip().upper()
    if nivel not in ("L", "M", "H", "V", "X"):
        messagebox.showerror("Nível inválido", "Escolha L, M, H, V ou X.")
        return

    dados = encontrar_grupos(estado["matriz"], nivel)
    if dados is None:
        apresentar_texto("Não foi possível calcular os grupos.")
        return

    linhas = [
        "GRUPOS DE COMBUSTÍVEL",
        "",
        f"Nível limite: {nivel}",
        f"Número de grupos: {dados['numero_grupos']}",
        f"Tamanhos dos grupos: {dados['tamanhos']}",
    ]

    if dados["numero_grupos"] > 0:
        linhas.extend([
            f"Tamanho do maior grupo: {dados['maior_tamanho']}",
            f"Primeira célula do maior grupo: {dados['primeira_celula_maior']}",
        ])
    else:
        linhas.append("Não foram encontrados grupos para este nível.")

    apresentar_texto("\n".join(linhas))


# ============================================================
# TAREFA 13 - CRIAR RELATÓRIO
# ============================================================

def gerar_relatorio_interface():
    """Pede o destino do relatório, gera o ficheiro e confirma a gravação."""
    if not exigir_matriz():
        return

    caminho = filedialog.asksaveasfilename(
        title="Guardar relatório",
        defaultextension=".txt",
        initialfile="relatorio.txt",
        filetypes=[("Ficheiros de texto", "*.txt")],
    )
    if not caminho:
        return

    dados_estatisticos = calcular_estatisticas(estado["matriz"])

    try:
        nome = escrever_relatorio(
            caminho,
            estado["regiao"],
            estado["data"],
            estado["hora"],
            estado["matriz"],
            dados_estatisticos,
        )
    except (OSError, ValueError, TypeError, IndexError) as erro:
        messagebox.showerror("Erro ao gerar relatório", str(erro))
        return

    apresentar_texto(
        "RELATÓRIO GERADO COM SUCESSO\n\n"
        f"Ficheiro: {nome}\n\n"
        "O relatório contém a matriz, o mapa de símbolos e as estatísticas."
    )
    messagebox.showinfo("Relatório", f"Relatório guardado em:\n{nome}")


# ============================================================
# TAREFA 14 - EQUIPAS DE COMBATE
# ============================================================

def distribuir_equipas():
    """Pede o número de equipas e executa a função existente do projeto."""
    if not exigir_matriz():
        return

    numero = simpledialog.askinteger(
        "Equipas de combate",
        "Introduza o número de equipas:",
        parent=janela,
        minvalue=1,
    )
    if numero is None:
        return

    # A função equipas_combate utiliza input() e print().
    # Aqui fornecemos o número através de input simulado e capturamos a saída,
    # sem alterar a função original nem a matriz carregada.
    memoria = StringIO()
    try:
        with patch.object(builtins, "input", return_value=str(numero)):
            with redirect_stdout(memoria):
                equipas_combate(estado["matriz"])
    except (ValueError, IndexError) as erro:
        messagebox.showerror("Erro nas equipas", str(erro))
        return

    apresentar_texto("DISTRIBUIÇÃO DAS EQUIPAS DE COMBATE\n\n" + memoria.getvalue())


# ============================================================
# TAREFA 15 - PERCURSO DE TRAVESSIA MAIS SEGURO
# ============================================================

def percurso_seguro():
    """Calcula e apresenta o perigo mínimo e uma rota de travessia."""
    if not exigir_matriz():
        return

    if not estado["matriz"] or not estado["matriz"][0]:
        apresentar_texto("Não é possível atravessar: a matriz está vazia.")
        return

    try:
        perigo, percurso = encontrar_caminho(estado["matriz"])
    except (IndexError, TypeError, ValueError) as erro:
        messagebox.showerror("Erro no percurso", str(erro))
        return

    if perigo is None or percurso is None:
        apresentar_texto("Não é possível atravessar.")
        return

    texto_percurso = " -> ".join(
        f"({linha}, {coluna})" for linha, coluna in percurso
    )

    apresentar_texto(
        "PERCURSO DE TRAVESSIA MAIS SEGURO\n\n"
        f"Risco mínimo: {perigo}\n"
        f"Número de células do percurso: {len(percurso)}\n\n"
        f"Percurso:\n{texto_percurso}"
    )


# ============================================================
# TAREFA 16 - TESTE DE FAIXA DE CONTENÇÃO
# ============================================================

def testar_faixa_interface():
    """Pede os dados necessários e apresenta o resultado do teste da faixa."""
    if not exigir_matriz():
        return

    if not estado["matriz"] or not estado["matriz"][0]:
        messagebox.showwarning("Matriz vazia", "A matriz não tem células.")
        return

    tipo = simpledialog.askstring(
        "Tipo de faixa",
        "Introduza R para linha ou C para coluna:",
        parent=janela,
    )
    if tipo is None:
        return

    tipo = tipo.strip().upper()
    if tipo not in ("R", "C"):
        messagebox.showerror("Faixa inválida", "Utilize R ou C.")
        return

    if tipo == "R":
        limite = len(estado["matriz"])
        nome_indice = "linha"
    else:
        limite = len(estado["matriz"][0])
        nome_indice = "coluna"

    indice = simpledialog.askinteger(
        "Índice da faixa",
        f"Introduza o índice da {nome_indice} (0 a {limite - 1}):",
        parent=janela,
        minvalue=0,
        maxvalue=limite - 1,
    )
    if indice is None:
        return

    matriz = estado["matriz"]
    linha_ignicao = pedir_coordenada("Linha da ignição:", len(matriz))
    if linha_ignicao is None:
        return
    coluna_ignicao = pedir_coordenada(
        "Coluna da ignição:",
        len(matriz[linha_ignicao]),
    )
    if coluna_ignicao is None:
        return

    linha_aldeia = pedir_coordenada("Linha da aldeia:", len(matriz))
    if linha_aldeia is None:
        return
    coluna_aldeia = pedir_coordenada(
        "Coluna da aldeia:",
        len(matriz[linha_aldeia]),
    )
    if coluna_aldeia is None:
        return

    vento = simpledialog.askstring(
        "Direção do vento",
        "Introduza a direção do vento: N, S, E ou W",
        parent=janela,
    )
    if vento is None:
        return

    try:
        dados = testar_faixa(
            matriz,
            (tipo, indice),
            (linha_ignicao, coluna_ignicao),
            (linha_aldeia, coluna_aldeia),
            vento.strip().upper(),
        )
    except (ValueError, TypeError, IndexError) as erro:
        messagebox.showerror("Erro no teste", str(erro))
        return

    texto = (
        "TESTE DE FAIXA DE CONTENÇÃO\n\n"
        f"Faixa: {tipo} {indice}\n\n"
        f"Sem faixa de contenção: "
        f"{'a aldeia arde' if dados['aldeia_arde_sem'] else 'a aldeia não arde'}.\n"
        f"Com faixa de contenção: "
        f"{'a aldeia arde' if dados['aldeia_arde_com'] else 'a aldeia não arde'}.\n\n"
        f"Conclusão: {dados['conclusao']}"
    )
    apresentar_texto(texto)


# ============================================================
# BOTÕES DO MENU LATERAL
# ============================================================

def criar_botao(texto, comando):
    """Cria um botão uniforme no menu lateral."""
    botao = ttk.Button(
        menu_lateral,
        text=texto,
        command=comando,
        style="Menu.TButton",
    )
    botao.pack(fill="x", padx=12, pady=2)


# Ações gerais relacionadas com os dados carregados.
criar_botao("1  - Carregar ficheiro", carregar_ficheiro)
criar_botao("2  - Consultar matriz", consultar_matriz)
criar_botao("3  - Mapa de risco", consultar_mapa_risco)
criar_botao("4  - Ajuste meteorológico", ajustar_risco)
criar_botao("5  - Estatísticas", calcular_estatisticas_interface)
criar_botao("6  - Faixas de contenção", consultar_faixas_candidatas)
criar_botao("7  - Torre de vigilância", localizar_torre_interface)
criar_botao("8  - Propagar 1 passo", propagar_um_passo_interface)
criar_botao("   Reiniciar propagação", reiniciar_propagacao)
criar_botao("9  - Simulação completa", simular_incendio_interface)
criar_botao("10 - Evolução das medições", analisar_evolucao)
criar_botao("11 - Percurso de evacuação", percurso_evacuacao_interface)
criar_botao("12 - Grupos de combustível", consultar_grupos)
criar_botao("13 - Gerar relatório", gerar_relatorio_interface)
criar_botao("14 - Equipas de combate", distribuir_equipas)
criar_botao("15 - Percurso mais seguro", percurso_seguro)
criar_botao("16 - Teste de faixa", testar_faixa_interface)

# Botão para fechar a aplicação.
ttk.Button(
    menu_lateral,
    text="Sair",
    command=janela.destroy,
    style="Acao.TButton",
).pack(side="bottom", fill="x", padx=12, pady=15)


# ============================================================
# MENSAGEM INICIAL E EXECUÇÃO
# ============================================================

apresentar_texto(
    "Bem-vindo/a ao Sistema de Monitorização do Risco de Incêndios.\n\n"
    "Para começar:\n"
    "1. Clique em 'Carregar ficheiro'.\n"
    "2. Selecione um ficheiro de medições, por exemplo Valbom.txt.\n"
    "3. Escolha uma das funcionalidades no menu lateral.\n\n"
    "Nota: a Tarefa 11 ainda não está integrada no projeto recebido."
)

# Inicia o ciclo principal do Tkinter e mantém a janela aberta.
janela.mainloop()
