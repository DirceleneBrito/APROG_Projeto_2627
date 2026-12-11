"""Propagação e simulação do incêndio (tarefas 8, 9 e apoio à 16)."""
from funcoes.matriz import classificar_valor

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
    


def simular_incendio(matriz, ignicao, vento):
    """Repete passos até o estado deixar de mudar."""
    # TODO: devolver mapa final, número de passos e percentagem que ardeu.
    


def testar_faixa(matriz, faixa, ignicao, aldeia, vento):
    """Compara simulação original e simulação com faixa (tarefa 16)."""
    # TODO: usar cópias e validar que faixa não cobre ignição/aldeia.
    
