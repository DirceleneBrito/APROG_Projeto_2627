# Importar as funções necessárias para classificar os valores
# da matriz e criar o mapa de risco.
from funcoes.matriz import classificar_valor, criar_mapa_risco

"""Propagação e simulação do incêndio (tarefas 8, 9 e apoio à 16)."""
def propagar_um_passo(matriz, a_arder, vento):
    """Devolve o novo estado de células a arder; atualização simultânea.

    ``a_arder`` contém posições (linha, coluna) que já estavam em combustão
    no início do passo. O resultado inclui essas posições e as novas ignições.
    """
    vento = vento.strip().upper()
    direcao_vento = {
        "N": (1, 0),   # O vento vem do Norte e sopra para Sul.
        "S": (-1, 0),  # O vento vem do Sul e sopra para Norte.
        "E": (0, -1),  # O vento vem de Este e sopra para Oeste.
        "W": (0, 1),   # O vento vem de Oeste e sopra para Este.
    }

    if vento not in direcao_vento:
        raise ValueError("A direção do vento deve ser N, S, E ou W.")

    # Guardar uma cópia do estado inicial impede propagação em cadeia no passo.
    incendio_inicio = list(a_arder)
    posicoes_ocupadas = set(incendio_inicio)
    novas_ignicoes = []

    vizinhos = [
        ("N", -1, 0),
        ("E", 0, 1),
        ("S", 1, 0),
        ("W", 0, -1),
    ]

    for linha, coluna in incendio_inicio:
        # Ignora posições inválidas para manter a função segura para reutilização.
        if not (0 <= linha < len(matriz)):
            continue
        if not (0 <= coluna < len(matriz[linha])):
            continue

        # Identifica o nível de risco da célula que já está a arder.
        nivel_origem = classificar_valor(matriz[linha][coluna])

        # As células dos níveis L e . não podem arder nem propagar o incêndio.
        if nivel_origem in (".", "L"):
            continue

        for _, deslocamento_linha, deslocamento_coluna in vizinhos:
            nova_linha = linha + deslocamento_linha
            nova_coluna = coluna + deslocamento_coluna

            if not (0 <= nova_linha < len(matriz)):
                continue
            if not (0 <= nova_coluna < len(matriz[nova_linha])):
                continue

            posicao = (nova_linha, nova_coluna)
            nivel_destino = classificar_valor(matriz[nova_linha][nova_coluna])

            # Células não combustíveis e de nível L nunca começam a arder.
            if nivel_destino in (".", "L"):
                continue

            # Uma célula M só começa a arder se estiver a favor do vento.
            if nivel_destino == "M" and (
                deslocamento_linha,
                deslocamento_coluna,
            ) != direcao_vento[vento]:
                continue

            if posicao not in posicoes_ocupadas:
                novas_ignicoes.append(posicao)
                posicoes_ocupadas.add(posicao)

    return incendio_inicio + novas_ignicoes





# TAREFA 16 - TESTE DE FAIXA DE CONTENÇÃO
def testar_faixa(matriz, faixa, ignicao, aldeia, vento):
    """
    Verifica se uma faixa de contenção consegue proteger a aldeia.

    Executa duas simulações:
    1. Sem faixa de contenção.
    2. Com faixa de contenção.

    Utiliza a função simular_incendio() da tarefa 9.
    """

    # Verificar se a matriz está vazia.
    if not matriz or not matriz[0]:
        raise ValueError("A matriz está vazia.")

    # Verificar se a faixa tem o formato correto.
    if not isinstance(faixa, tuple) or len(faixa) != 2:
        raise ValueError(
            "Utilize o formato ('R', índice) ou ('C', índice)."
        )

    # Separar o tipo de faixa e o respetivo índice.
    tipo_faixa, indice = faixa

    # Converter o tipo de faixa para maiúsculas.
    tipo_faixa = tipo_faixa.strip().upper()

    # Verificar se o tipo de faixa é válido.
    if tipo_faixa not in ("R", "C"):
        raise ValueError("Tipo de faixa inválido. Utilize R ou C.")

    # Verificar se o índice é um número inteiro.
    if not isinstance(indice, int):
        raise ValueError("O índice da faixa deve ser um número inteiro.")

    # Verificar se a linha ou coluna escolhida existe.
    if tipo_faixa == "R":

        if not (0 <= indice < len(matriz)):
            raise ValueError("A linha da faixa está fora dos limites.")

    else:

        if not (0 <= indice < len(matriz[0])):
            raise ValueError("A coluna da faixa está fora dos limites.")

    # Obter as coordenadas da ignição e da aldeia.
    linha_ignicao, coluna_ignicao = ignicao
    linha_aldeia, coluna_aldeia = aldeia

    # Verificar se a ignição está dentro da matriz.
    if not (0 <= linha_ignicao < len(matriz)):
        raise ValueError("A linha da ignição está fora dos limites.")

    if not (0 <= coluna_ignicao < len(matriz[linha_ignicao])):
        raise ValueError("A coluna da ignição está fora dos limites.")

    # Verificar se a aldeia está dentro da matriz.
    if not (0 <= linha_aldeia < len(matriz)):
        raise ValueError("A linha da aldeia está fora dos limites.")

    if not (0 <= coluna_aldeia < len(matriz[linha_aldeia])):
        raise ValueError("A coluna da aldeia está fora dos limites.")

    # Verificar se a faixa cobre a ignição ou a aldeia.
    if tipo_faixa == "R":

        if indice == linha_ignicao or indice == linha_aldeia:
            raise ValueError(
                "A faixa não pode cobrir a ignição nem a aldeia."
            )

    else:

        if indice == coluna_ignicao or indice == coluna_aldeia:
            raise ValueError(
                "A faixa não pode cobrir a ignição nem a aldeia."
            )

    # PRIMEIRA SIMULAÇÃO: SEM FAIXA DE CONTENÇÃO
    # Executar a simulação utilizando a matriz original.
    resultado_sem_faixa = simular_incendio(
        matriz,
        ignicao,
        vento,
        detalhado=True
    )

    # CRIAR UMA CÓPIA DA MATRIZ
    # Criar uma nova lista para guardar a cópia da matriz.
    matriz_com_faixa = []

    # Copiar cada linha da matriz original.
    for linha in matriz:
        matriz_com_faixa.append(linha[:])

    # APLICAR A FAIXA DE CONTENÇÃO
    # Se a faixa for uma linha, converter os seus valores em -1.
    if tipo_faixa == "R":

        for coluna in range(len(matriz_com_faixa[indice])):
            matriz_com_faixa[indice][coluna] = -1

    # Se a faixa for uma coluna, converter os seus valores em -1.
    else:

        for linha in range(len(matriz_com_faixa)):
            matriz_com_faixa[linha][indice] = -1

    # SEGUNDA SIMULAÇÃO: COM FAIXA DE CONTENÇÃO
    # Executar a simulação utilizando a matriz com a faixa.
    resultado_com_faixa = simular_incendio(
        matriz_com_faixa,
        ignicao,
        vento,
        detalhado=True
    )

    # Verificar se a aldeia ardeu sem a faixa de contenção.
    aldeia_arde_sem = aldeia in resultado_sem_faixa["a_arder"]

    # Verificar se a aldeia ardeu com a faixa de contenção.
    aldeia_arde_com = aldeia in resultado_com_faixa["a_arder"]

    # DETERMINAR A CONCLUSÃO
    # Se a aldeia não ardeu sem faixa, não estava em risco.
    if not aldeia_arde_sem:

        conclusao = "A aldeia não estava em risco."

    # Se ardeu sem faixa, mas não ardeu com faixa, está protegida.
    elif aldeia_arde_sem and not aldeia_arde_com:

        conclusao = "A faixa de contenção protege a aldeia."

    # Se ardeu nas duas simulações, a faixa não protegeu.
    else:

        conclusao = "A faixa de contenção não protege a aldeia."

    # Devolver os resultados para serem apresentados no menu.
    return {
        "aldeia_arde_sem": aldeia_arde_sem,
        "aldeia_arde_com": aldeia_arde_com,
        "conclusao": conclusao
    }
