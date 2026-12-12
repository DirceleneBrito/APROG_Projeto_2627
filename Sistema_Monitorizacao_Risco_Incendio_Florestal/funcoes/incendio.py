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


#Tarefa 9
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

    #nao é preciso explicar esta linha, conceito de matematica basico
    percentagem_cells_que_queimaram = (numeroBurnedCells / numeroTotalCells) * 100 #de todas as celulas *COMBUSTIVEIS*, ver quantas foram queimadas e multiplicar por cem para obter uma percentagem

    #nesta linha converti a matriz do user que esta com numeros para a matriz de simbolos, ja q o output do teste da tarefa 9 pede com esse formato
    matrizTarefa9 = criar_mapa_risco(matriz)

    for tuplo in ListaAtualizadaEcomparacao: #percorrer as coordenadas de todas as cells que queimaram
        i = tuplo[0] #obter o numero da linha
        j = tuplo[1] #obter o numero da coluna
        matrizTarefa9[i][j] = "*" #substituir a cell queimada, situada na linha i, coluna j por um * como pedido no enunciado
    
    return (f"Steps that changed something: {contadorDePassos}\n"f"Combustile cells burned: {percentagem_cells_que_queimaram:.2f}%\n"f"Final map:\n{matrizTarefa9}")
    


def testar_faixa(matriz, faixa, ignicao, aldeia, vento):
    """Compara simulação original e simulação com faixa (tarefa 16)."""
    # TODO: usar cópias e validar que faixa não cobre ignição/aldeia.
    
