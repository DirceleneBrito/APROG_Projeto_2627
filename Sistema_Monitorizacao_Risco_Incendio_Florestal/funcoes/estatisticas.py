
"""Estatísticas e comparação de medições (tarefas 5 e parte da 10)."""


def calcular_estatisticas(matriz):
    """Devolve percentagens por nível, média e máximo com posição.

    As células -1 são ignoradas.
    Se o máximo aparecer mais do que uma vez, devolve a primeira posição.
    """

    # Criar um contador para cada nível de risco.
    contagens = {
        "L": 0,  # Baixo: valores entre 0 e 19
        "M": 0,  # Moderado: valores entre 20 e 39
        "H": 0,  # Elevado: valores entre 40 e 59
        "V": 0,  # Muito elevado: valores entre 60 e 79
        "X": 0   # Máximo: valores iguais ou superiores a 80
    }

    # Inicializar as variáveis utilizadas nos cálculos.
    quantidade = 0
    soma = 0
    valor_maximo = None
    posicao_maximo = None

    # Percorrer todas as linhas da matriz.
    for i in range(len(matriz)):

        # Percorrer todas as colunas da linha atual.
        for j in range(len(matriz[i])):

            # Obter o valor da célula atual.
            valor = matriz[i][j]

            # Ignorar as células com valor -1 (não combustíveis).
            if valor == -1:
                continue

            # Contar a célula e adicionar o valor à soma.
            quantidade += 1
            soma += valor

            # Identificar o nível de risco correspondente ao valor.
            if valor <= 19:
                contagens["L"] += 1
            elif valor <= 39:
                contagens["M"] += 1
            elif valor <= 59:
                contagens["H"] += 1
            elif valor <= 79:
                contagens["V"] += 1
            else:
                contagens["X"] += 1

            # Verificar se o valor atual é o maior encontrado.
            if valor_maximo is None or valor > valor_maximo:
                valor_maximo = valor

                # Guardar a posição do maior valor (linha, coluna).
                # Como usamos >, em caso de empate fica a primeira posição.
                posicao_maximo = (i, j)

    # Criar o dicionário que vai guardar as percentagens.
    percentagens = {}

    # Verificar se existem células combustíveis.
    if quantidade == 0:

        # Se não existirem, todas as percentagens ficam a zero.
        for nivel in contagens:
            percentagens[nivel] = 0.0

        # Não é possível calcular a média.
        media = None

    else:

        # Calcular a percentagem de cada nível de risco.
        for nivel in contagens:
            percentagens[nivel] = round(
                contagens[nivel] / quantidade * 100, 2
            )

        # Calcular a média dos valores das células combustíveis.
        media = round(soma / quantidade, 2)

    # Devolver todos os resultados num dicionário.
    return {
        "percentagens": percentagens,
        "media": media,
        "maximo": valor_maximo,
        "posicao_maximo": posicao_maximo
    }


def comparar_medicoes(medicao_inicial, medicao_final):
    """Compara níveis entre medições e encontra os três maiores aumentos."""

    # TODO: implementar a tarefa 10.
    # Esta função ainda não está implementada.
