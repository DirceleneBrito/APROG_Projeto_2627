from pathlib import Path
import sys

# Obtém a pasta principal do projeto, um nível acima de testes.
pasta_projeto = Path(__file__).resolve().parent.parent

# Permite importar as funções do projeto.
sys.path.insert(0, str(pasta_projeto))

# Importa as funções já existentes.
from funcoes.ficheiros import Load
from funcoes.incendio import propagar_um_passo


def carregar_matriz_valbom():
    """Carrega a matriz real para os testes de integração."""
    ficheiro = pasta_projeto / "dados" / "Valbom.txt"
    dados = Load(str(ficheiro))
    assert dados is not None, "Não foi possível carregar dados/Valbom.txt."
    return dados[3]


def matriz_centrada(nivel_ignicao):
    """Cria um cenário pequeno para isolar uma regra de propagação."""
    matriz = [[80, 80, 80], [80, nivel_ignicao, 80], [80, 80, 80]]
    return matriz


def testar_propagacao_com_dados_valbom_e_limites():
    matriz = carregar_matriz_valbom()
    copia_original = [linha.copy() for linha in matriz]

    # A ignição está na primeira linha; o vizinho Norte está fora da matriz.
    resultado = propagar_um_passo(matriz, [(0, 5)], "N")

    assert set(resultado) == {(0, 5), (0, 6), (1, 5), (0, 4)}
    assert matriz == copia_original


def testar_niveis_h_v_x_propagam_nas_quatro_direcoes():
    esperado = {(1, 1), (0, 1), (1, 2), (2, 1), (1, 0)}

    for nivel in (50, 70, 80):  # H, V e X.
        matriz = [[nivel, nivel, nivel], [nivel, 80, nivel], [nivel, nivel, nivel]]
        for vento in ("N", "S", "E", "W"):
            resultado = propagar_um_passo(
                matriz,
                [(1, 1)],
                vento
            )
            assert set(resultado) == esperado


def testar_nivel_m_so_propaga_a_favor_do_vento():
    destino_por_vento = {
        "N": (2, 1),
        "S": (0, 1),
        "E": (1, 0),
        "W": (1, 2),
    }

    matriz = [[25, 25, 25], [25, 80, 25], [25, 25, 25]]

    for vento, destino in destino_por_vento.items():
        resultado = propagar_um_passo(matriz, [(1, 1)], vento)
        assert set(resultado) == {(1, 1), destino}


def testar_nivel_l_nao_incendeia():
    matriz = [[10, 10, 10], [10, 80, 10], [10, 10, 10]]
    resultado = propagar_um_passo(matriz, [(1, 1)], "N")
    assert resultado == [(1, 1)]


def testar_destinos_l_e_nao_combustiveis_nao_ardem():
    matriz = matriz_centrada(80)
    matriz[0][1] = -1
    matriz[1][0] = 10

    resultado = propagar_um_passo(matriz, [(1, 1)], "N")

    assert set(resultado) == {(1, 1), (1, 2), (2, 1)}


def testar_propagacao_simultanea_sem_encadeamento():
    matriz = [[80, 80, 80], [80, 80, 80], [80, 80, 80]]

    resultado = propagar_um_passo(matriz, [(1, 1)], "N")

    # As quatro células adjacentes ardem; os cantos não propagam neste passo.
    assert set(resultado) == {(1, 1), (0, 1), (1, 2), (2, 1), (1, 0)}


def testar_estado_inicial_nao_e_alterado():
    matriz = matriz_centrada(80)
    a_arder = [(1, 1)]
    estado_original = a_arder.copy()

    propagar_um_passo(matriz, a_arder, "W")

    assert a_arder == estado_original


def testar_direcao_de_vento_invalida():
    matriz = matriz_centrada(80)

    try:
        propagar_um_passo(matriz, [(1, 1)], "NE")
    except ValueError:
        return

    assert False, "A função devia rejeitar uma direção de vento inválida."


if __name__ == "__main__":
    testar_propagacao_com_dados_valbom_e_limites()
    testar_niveis_h_v_x_propagam_nas_quatro_direcoes()
    testar_nivel_m_so_propaga_a_favor_do_vento()
    testar_nivel_l_nao_incendeia()
    testar_destinos_l_e_nao_combustiveis_nao_ardem()
    testar_propagacao_simultanea_sem_encadeamento()
    testar_estado_inicial_nao_e_alterado()
    testar_direcao_de_vento_invalida()
    print("Todos os testes da Tarefa 8 passaram.")