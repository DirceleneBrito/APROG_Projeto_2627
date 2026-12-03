"""Propagação e simulação do incêndio (tarefas 8, 9 e apoio à 16)."""


def propagar_um_passo(matriz, a_arder, vento):
    """Devolve o novo estado de células a arder; atualização simultânea."""
    # TODO: vizinhos N/E/S/W; H/V/X sempre, M apenas na direção do vento.
    raise NotImplementedError


def simular_incendio(matriz, ignicao, vento):
    """Repete passos até o estado deixar de mudar."""
    # TODO: devolver mapa final, número de passos e percentagem que ardeu.
    raise NotImplementedError


def testar_faixa(matriz, faixa, ignicao, aldeia, vento):
    """Compara simulação original e simulação com faixa (tarefa 16)."""
    # TODO: usar cópias e validar que faixa não cobre ignição/aldeia.
    raise NotImplementedError
