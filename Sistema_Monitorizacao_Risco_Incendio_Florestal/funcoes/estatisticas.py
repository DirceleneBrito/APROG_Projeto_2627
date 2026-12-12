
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
    """Compara duas medições e calcula as alterações entre elas.

    Devolve:
    - A percentagem de células cujo nível de risco mudou.
    - As três células com maior aumento de valor.

    As células -1 são ignoradas.
    """

    # Verificar se as duas matrizes têm o mesmo número de linhas.
    if len(medicao_inicial) != len(medicao_final):
        raise ValueError("As matrizes têm dimensões diferentes.")

    # Verificar se cada linha tem o mesmo número de colunas.
    for i in range(len(medicao_inicial)):
        if len(medicao_inicial[i]) != len(medicao_final[i]):
            raise ValueError("As matrizes têm dimensões diferentes.")

    # Contadores para calcular a percentagem de alterações.
    total_celulas = 0
    celulas_alteradas = 0

    # Lista que guarda os aumentos de cada célula.
    aumentos = []

    # Percorrer todas as células das matrizes.
    for i in range(len(medicao_inicial)):
        for j in range(len(medicao_inicial[i])):

            valor_inicial = medicao_inicial[i][j]
            valor_final = medicao_final[i][j]

            # Ignorar células não combustíveis em qualquer medição.
            if valor_inicial == -1 or valor_final == -1:
                continue

            # Esta célula pode ser considerada na comparação.
            total_celulas += 1

            # Determinar o nível de risco inicial.
            if valor_inicial <= 19:
                nivel_inicial = "L"
            elif valor_inicial <= 39:
                nivel_inicial = "M"
            elif valor_inicial <= 59:
                nivel_inicial = "H"
            elif valor_inicial <= 79:
                nivel_inicial = "V"
            else:
                nivel_inicial = "X"

            # Determinar o nível de risco final.
            if valor_final <= 19:
                nivel_final = "L"
            elif valor_final <= 39:
                nivel_final = "M"
            elif valor_final <= 59:
                nivel_final = "H"
            elif valor_final <= 79:
                nivel_final = "V"
            else:
                nivel_final = "X"

            # Contar a célula se o nível de risco mudou.
            if nivel_inicial != nivel_final:
                celulas_alteradas += 1

            # Calcular o aumento entre os dois valores.
            aumento = valor_final - valor_inicial

            # Guardar apenas os aumentos positivos.
            if aumento > 0:
                aumentos.append((i, j, aumento))

    # Calcular a percentagem de células que mudaram de nível.
    if total_celulas == 0:
        percentagem = 0.0
    else:
        percentagem = round(
            celulas_alteradas / total_celulas * 100, 2
        )

    # Ordenar os aumentos:
    # primeiro o maior aumento;
    # em caso de empate, a primeira posição por linhas.
    aumentos.sort(key=lambda elemento: (
        -elemento[2], elemento[0], elemento[1]
    ))

    # Selecionar os três maiores aumentos.
    tres_maiores = aumentos[:3]

    # Devolver os resultados.
    return {
        "percentagem_alteracao": percentagem,
        "maiores_aumentos": tres_maiores
    }

