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


def classificar_valor(valor):
    """Devolve '.', L, M, H, V ou X conforme o valor."""
    # TODO: -1 -> '.', 0-19 -> L, 20-39 -> M, 40-59 -> H,
    # 60-79 -> V, 80 ou mais -> X.
    raise NotImplementedError


def criar_mapa_risco(matriz):
    """Devolve uma nova matriz com os símbolos dos níveis de risco."""
    # TODO
    raise NotImplementedError


def ajustar_matriz(matriz, percentagem):
    """Devolve matriz ajustada, sem alterar células -1."""
    # TODO: arredondamento das metades para cima, nunca abaixo de zero.
    raise NotImplementedError
