"""Funções pequenas reutilizadas por vários módulos."""

DIRECOES = {
    "N": (-1, 0),
    "S": (1, 0),
    "E": (0, 1),
    "W": (0, -1),
}


def dentro_matriz(linha, coluna, numero_linhas, numero_colunas):
    """Indica se uma posição pertence à matriz."""
    return 0 <= linha < numero_linhas and 0 <= coluna < numero_colunas


def copiar_matriz(matriz):
    """Cria uma cópia independente de uma matriz (lista de listas)."""
    return [linha[:] for linha in matriz]
