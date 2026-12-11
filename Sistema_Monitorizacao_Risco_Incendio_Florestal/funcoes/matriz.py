"""Operações básicas sobre a matriz (tarefas 2, 3 e 4)."""

#Tarefa 2
def texto_cel(valor):
    """Esta função serve para definir os numeros como texto, e os -1 como --"""
    if valor == -1:
        return "--"
    else:
        return str(valor)
    #str(valor) significa que os números que estão em valor serão convertidos em texto dentro desta função.

def mostrar_matriz(matriz):
    """Apresenta a matriz alinhada à direita"""
    largura = 0
    #Usei largura para medir a distância entre os números.
    for linha in matriz:
        for valor in linha:
            texto = texto_cel(valor)
            #Aqui defino o valor de texto como o valor da célula, pois agora os valores são tratados como texto e não como números.
            if len(texto)>largura:
                #len(texto) serve para que o programa saiba quantos caracteres tem cada número.
                largura = len(texto)
                #Aqui largura será igual ao maior número de caracteres, para depois poder alinhar os valores.

    for linha in matriz:
        texto = []
        #Isto serve para criar uma lista vazia para depois adicionar os números.
        for valor in linha:
            texto.append(texto_cel(valor).rjust(largura))
            #Primeiro, a função .append serve para adicionar os valores à lista criada anteriormente.
            #Segundo, a função .rjust serve para adicionar espaços à esquerda dos números, utilizando a largura já definida.
        print(" ".join(texto))
        #Por último, o " ".join serve para juntar todos os valores da linha e apresentá-los.

# Tarefa 3
def classificar_valor(valor):
    """Devolve '.', L, M, H, V ou X conforme o valor."""
    #Esta funçao recebe os valores de uma lista e classifica-os de acordo com os seguintes critérios:
    if valor == -1:
        return "."
    
    if valor >= 0 and valor <= 19:
        return "L"
    elif valor >= 20 and valor <= 39:
        return "M"
    elif valor >= 40 and valor <= 59:
        return "H"
    elif valor >= 60 and valor <= 79:
        return "V"
    else:
        return "X"


def criar_mapa_risco(matriz):
    """Devolve uma nova matriz com os símbolos dos níveis de risco."""
<<<<<<< HEAD
    linhas_mapa = [] #guarda cada linha, em que os valores ja foram convertidos em simbolos
=======
>>>>>>> cce13f6b5dc88a7a576e81c1039852551ee3f308

    # Criar uma lista vazia para guardar o mapa de risco.
    mapa = []

    # Percorrer todas as linhas da matriz original.
    for linha in matriz:
<<<<<<< HEAD
        nova_linha = [] #guarda os simbolos de uma linha

        for valor in linha: #percorre os valores de uma linha
            simbolo = classificar_valor(valor) #converte cada valor de acordo com as regras definidas no enunciado
            nova_linha.append(simbolo) #adicionar o simbolo à nova_linha

        linhas_mapa.append(nova_linha) #adicionar esse linha com simbolos à matriz (linhas_mapa), originando assim uma matriz aonde os valores sao simbolo de risco

    return linhas_mapa
=======

        # Criar uma lista vazia para guardar os símbolos da linha.
        nova_linha = []

        # Percorrer todos os valores da linha.
        for valor in linha:

            # Classificar o valor e obter o respetivo símbolo.
            simbolo = classificar_valor(valor)

            # Adicionar o símbolo à nova linha.
            nova_linha.append(simbolo)

        # Adicionar a linha completa ao mapa de risco.
        mapa.append(nova_linha)

    # Devolver a matriz de símbolos.
    return mapa
>>>>>>> cce13f6b5dc88a7a576e81c1039852551ee3f308


# Tarefa 4
def ajustar_matriz(matriz, percentagem):
    """Devolve uma matriz ajustada meteorologicamente, sem alterar a original.

    ``percentagem`` pode ser positiva, negativa ou decimal. As células
    combustíveis são arredondadas ao inteiro mais próximo, com metades para
    cima; as células não combustíveis (-1) são preservadas.
    """
    # Cria uma matriz nova para manter a matriz recebida sem alterações.
    matriz_ajustada = []

    for linha in matriz:
        # Cria uma nova lista para guardar os valores da linha ajustada.
        nova_linha = []
        for valor in linha:
            # O valor -1 identifica uma célula não combustível e fica igual.
            if valor == -1:
                nova_linha.append(-1)
            else:
                # Aplica a percentagem: valor original * (1 + percentagem / 100).
                novo_valor = valor * (1 + percentagem / 100)

                # Garante que o resultado não fica abaixo de zero.
                if novo_valor < 0:
                    novo_valor = 0

                # Somar 0.5 antes de converter para inteiro arredonda metades para cima.
                nova_linha.append(int(novo_valor + 0.5))

        # Adiciona a linha ajustada à nova matriz.
        matriz_ajustada.append(nova_linha)

    return matriz_ajustada 