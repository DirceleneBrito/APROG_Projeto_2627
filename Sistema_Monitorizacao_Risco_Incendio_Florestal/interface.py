
# Importa a biblioteca tkinter, que permite criar interfaces gráficas em Python.
# O "as tk" permite utilizar o nome tk em vez de escrever tkinter em todas as instruções.
import tkinter as tk


# ==================================================
# JANELA PRINCIPAL
# ==================================================

# Cria a janela principal da aplicação.
janela = tk.Tk()

# Define o título que aparece na parte superior da janela.
janela.title("Sistema de Monitorização do Risco de Incêndios")

# Define as dimensões da janela:
# 900 corresponde à largura e 600 corresponde à altura, em píxeis.
janela.geometry("900x600")

# Define a cor de fundo da janela.
janela.configure(bg="#ffffff")


# ==================================================
# FUNÇÕES DOS BOTÕES
# ==================================================

# Esta função é executada quando o utilizador clica no botão
# "Carregar ficheiro".
def carregar_ficheiro():

    # Altera o texto da área de resultados para informar
    # que o utilizador deve selecionar um ficheiro.
    resultado.config(text="Selecionar ficheiro para carregar.")


# Esta função é executada quando o utilizador clica no botão
# "Consultar matriz".
def consultar_matriz():

    # Apresenta uma mensagem na área de resultados,
    # indicando que será consultada a matriz da região.
    resultado.config(text="Consultar matriz da região.")


# Esta função é executada quando o utilizador clica no botão
# "Calcular estatísticas".
def calcular_estatisticas():

    # Apresenta uma mensagem a indicar que serão calculadas
    # as estatísticas do risco.
    resultado.config(text="Calcular estatísticas do risco.")


# Esta função é executada quando o utilizador clica no botão
# "Simular incêndio".
def simular_incendio():

    # Apresenta uma mensagem a indicar que será iniciada
    # a simulação do incêndio.
    resultado.config(text="Iniciar simulação do incêndio.")


# Esta função é executada quando o utilizador clica no botão
# "Percurso mais seguro".
def percurso_seguro():

    # Apresenta uma mensagem a indicar que será calculado
    # o percurso mais seguro para atravessar a região.
    resultado.config(text="Calcular percurso mais seguro.")


# ==================================================
# TÍTULO
# ==================================================

# Cria um elemento Label, utilizado para apresentar texto na janela.
# O título é colocado dentro da janela principal.
titulo = tk.Label(
    janela,

    # Texto que será apresentado no título.
    text="Bem Vindo/a\nSistema de Monitorização do Risco de Incêndios",

    # Define o tipo de letra, o tamanho e o estilo (negrito).
    font=("Arial", 20, "bold"),

    # Define a cor de fundo do título.
    bg="#ffffff",

    # Define a cor das letras do título.
    fg="#8e92a5"
)

# Coloca o título na janela.
# pady=30 define um espaço vertical de 30 píxeis à volta do elemento.
titulo.pack(pady=30)


# ==================================================
# PAINEL DOS BOTÕES
# ==================================================

# Cria um painel (Frame) dentro da janela principal.
# Este painel serve para agrupar e organizar os botões.
painel = tk.Frame(
    janela,

    # Define a cor de fundo do painel.
    bg="#e8f0e8"
)

# Coloca o painel na janela principal.
# pady=20 cria um espaço vertical de 20 píxeis.
painel.pack(pady=20)


# ==================================================
# BOTÃO 1 - CARREGAR FICHEIRO
# ==================================================

# Cria um botão para permitir ao utilizador carregar um ficheiro.
tk.Button(
    painel,

    # Texto apresentado no botão.
    text="Carregar ficheiro",

    # Define a largura do botão.
    width=30,

    # Define a altura do botão.
    height=2,

    # Indica a função que será executada quando o botão for clicado.
    command=carregar_ficheiro

# Coloca o botão no painel.
# pady=8 cria um espaço vertical entre os botões.
).pack(pady=8)


# ==================================================
# BOTÃO 2 - CONSULTAR MATRIZ
# ==================================================

# Cria um botão para consultar a matriz da região.
tk.Button(
    painel,

    # Texto apresentado no botão.
    text="Consultar matriz",

    # Define a largura do botão.
    width=30,

    # Define a altura do botão.
    height=2,

    # Associa o botão à função consultar_matriz().
    command=consultar_matriz

# Coloca o botão no painel.
).pack(pady=8)


# ==================================================
# BOTÃO 3 - CALCULAR ESTATÍSTICAS
# ==================================================

# Cria um botão para calcular as estatísticas do risco.
tk.Button(
    painel,

    # Texto apresentado no botão.
    text="Calcular estatísticas",

    # Define a largura do botão.
    width=30,

    # Define a altura do botão.
    height=2,

    # Associa o botão à função calcular_estatisticas().
    command=calcular_estatisticas

# Coloca o botão no painel.
).pack(pady=8)


# ==================================================
# BOTÃO 4 - SIMULAR INCÊNDIO
# ==================================================

# Cria um botão para iniciar a simulação do incêndio.
tk.Button(
    painel,

    # Texto apresentado no botão.
    text="Simular incêndio",

    # Define a largura do botão.
    width=30,

    # Define a altura do botão.
    height=2,

    # Associa o botão à função simular_incendio().
    command=simular_incendio

# Coloca o botão no painel.
).pack(pady=8)


# ==================================================
# BOTÃO 5 - PERCURSO MAIS SEGURO
# ==================================================

# Cria um botão para calcular o percurso de travessia mais seguro.
tk.Button(
    painel,

    # Texto apresentado no botão.
    text="Percurso mais seguro",

    # Define a largura do botão.
    width=30,

    # Define a altura do botão.
    height=2,

    # Associa o botão à função percurso_seguro().
    command=percurso_seguro

# Coloca o botão no painel.
).pack(pady=8)


# ==================================================
# ÁREA DE RESULTADOS
# ==================================================

# Cria um elemento Label para apresentar mensagens ao utilizador.
# Inicialmente, apresenta uma mensagem a pedir que selecione uma funcionalidade.
resultado = tk.Label(
    janela,

    # Texto apresentado inicialmente.
    text="Selecione uma funcionalidade.",

    # Define o tipo e o tamanho da letra.
    font=("Arial", 12),

    # Define a cor de fundo da área de resultados.
    bg="#e8f0e8",

    # Define a cor do texto.
    fg="#333333"
)

# Coloca a área de resultados na janela principal.
# pady=30 cria um espaço vertical de 30 píxeis.
resultado.pack(pady=30)


# ==================================================
# EXECUÇÃO DA INTERFACE
# ==================================================

# Inicia o ciclo principal da interface gráfica.
# Mantém a janela aberta e permite ao utilizador interagir
# com os botões e restantes elementos.
# O programa continua a funcionar até a janela ser fechada.
janela.mainloop()
