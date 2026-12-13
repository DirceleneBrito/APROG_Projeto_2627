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

# TAREFA 9 - SIMULAÇÃO COMPLETA DO INCÊNDIO
def simular_incendio(matriz, ignicao, vento):
    """Repete passos até o estado deixar de mudar."""

#A logica para calcular o numero desteps é termos 2 listas, uma lista atrasada e uma atualizada.
#Depois é so compara as duas listas e se a lista atualizada tiver sempre "um passo a frente" da lista atrasada quer dizer que há propagacao de fogo
#uma vez que a lista atrasada torna-se igual a lista atualizada, quer dizer que deixou de haver propagacao de fogo

    ListaBurnedCellsAtrasada = [ignicao] #lista aonde tem a coordenada (tuple: linha, coluna) da celula de igniçao introduzida pelo user

    contadorDePassos = 0 #isto conta os passos de cada propagacao

    numeroTotalCells = 0 #numero total de celulas combustiveis

# este loop diz o numero total de cells combustiveis, logo ignora todas as nao combustiveis
    for linha in matriz:
        for valor in linha:
            if valor != -1:
                numeroTotalCells += 1

    #definimos um loop em que executa a tarefa 8 (propagar 1 passo) e vai continuar a executar enquanto houver celulas para ser queimadas
    while True:
        ListaAtualizadaEcomparacao = propagar_um_passo(matriz, ListaBurnedCellsAtrasada, vento) #obtem se a lista constituida pela celula ignition (a que começou com o fogo) + as celulas vizinhas que foram queimadas

        if ListaAtualizadaEcomparacao == ListaBurnedCellsAtrasada: #caso ambas sejam iguais, ja nao ha mais propagacao, com isso salta para fora do loop e a simulaçao do fogo acaba
            break

        contadorDePassos += 1 #com a execuçao da linha a cima do statement if, uma propagacao é simulada entao o step fica mais um e sempre assim
        ListaBurnedCellsAtrasada = ListaAtualizadaEcomparacao #Atualiza-se a lista que está atrasada e depois no inicio do loop, a lista "ListaAtualizadaEcomparacao" acaba por ser atualizada denovo e depois compara com os dados da iteraçao anterior

    #quando já nao ha mais propagaçao do fogo, saimos do loop e vemos o tamanho da lista, com isso obtemos o numero de burned cells
    #que acaba por ser quantas tuplos (coordenadas: linha, coluna) a matriz atualizada tem.

    numeroBurnedCells = len(ListaAtualizadaEcomparacao)

    #o numero totalcells e numeroburnedcells vai ser util para o calcula da percentagem de burned cells como pede no enunciado

    percentagem_cells_que_queimaram = (numeroBurnedCells / numeroTotalCells) * 100 #de todas as celulas *COMBUSTIVEIS*, ver quantas foram queimadas e multiplicar por cem para obter uma percentagem

    matrizTarefa9 = criar_mapa_risco(matriz)

    for tuplo in ListaAtualizadaEcomparacao: #percorrer as coordenadas de todas as cells que queimaram
        i = tuplo[0] #obter o numero da linha
        j = tuplo[1] #obter o numero da coluna
        matrizTarefa9[i][j] = "*" #substituir a cell queimada, situada na linha i, coluna j por um * como pedido no enunciado

    # a matrizTarefa9 tem o layout listas dentro de uma lista so que quero o layout de uma matriz a serio, entao eu vou construir o loop que ja usei varias vezes para construir uma matriz nova, so que a matriz nova que vou criar vai ter um layout diferente e nao valores diferentes:

    matrizTarefa9NovoLayout = []

    for row in matrizTarefa9:
        new_row = []
        for value in row:
            new_row.append(value)
        matrizTarefa9NovoLayout.append(" ".join(new_row))

    final_map = "\n".join(matrizTarefa9NovoLayout) #a matriz com o novo layout esta armazenado nessa variavel, agora so falta meter no return

    return (f"Passos em que ocorreu alguma alteração: {contadorDePassos}\n"f"Células combustíveis que arderam: {percentagem_cells_que_queimaram:.2f}%\n"f"Mapa final:\n{final_map}")



# FUNÇÃO AUXILIAR DA TAREFA 16
def obter_celulas_ardidas(resultado):
    """
    Extrai as coordenadas das células ardidas a partir
    do texto devolvido pela função simular_incendio().
    """

    # Separar o texto do mapa final do restante resultado.
    partes = resultado.split("Mapa final:\n")

    # Verificar se o resultado contém o mapa final.
    if len(partes) != 2:
        raise ValueError("Não foi possível obter o mapa final.")

    # Obter as linhas do mapa.
    linhas_mapa = partes[1].strip().splitlines()

    # Criar uma lista para guardar as coordenadas ardidas.
    celulas_a_arder = []

    # Percorrer todas as linhas do mapa.
    for linha in range(len(linhas_mapa)):

        # Separar os símbolos da linha.
        valores = linhas_mapa[linha].split()

        # Percorrer todas as colunas.
        for coluna in range(len(valores)):

            # O símbolo * representa uma célula que ardeu.
            if valores[coluna] == "*":

                # Guardar a coordenada da célula ardida.
                celulas_a_arder.append((linha, coluna))
    return celulas_a_arder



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
        vento
    )
    # Obter as coordenadas das células ardidas a partir do mapa final.
    celulas_sem_faixa = obter_celulas_ardidas(
        resultado_sem_faixa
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
        vento
    )

    # Obter as coordenadas das células ardidas a partir do mapa final.
    celulas_com_faixa = obter_celulas_ardidas(
        resultado_com_faixa
    )

    # Verificar se a aldeia ardeu sem a faixa de contenção.
    aldeia_arde_sem = aldeia in celulas_sem_faixa

    # Verificar se a aldeia ardeu com a faixa de contenção.
    aldeia_arde_com = aldeia in celulas_com_faixa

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