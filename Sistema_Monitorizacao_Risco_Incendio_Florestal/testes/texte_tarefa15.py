"""Testes automáticos da tarefa 15."""

# Importar ferramentas para trabalhar com caminhos e pastas.
from pathlib import Path
import sys

# Obter o caminho da pasta principal do projeto e adicioná-lo ao Python.
PASTA_PROJETO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PASTA_PROJETO))

# Importar as funções (ajustar o nome do ficheiro se for diferente de analise).
from funcoes.ficheiros import Load
from funcoes.percursos import lim_movimentos, percurso_correto, encontrar_caminho

# Matriz 3x3 usada em vários testes (calculada à mão).
MATRIZ_3X3 = [[5, 90, 5],
              [8, 7, 9],
              [50, 60, 6]]


def rota_valida(matriz, percurso, perigo):
    """Verifica se o percurso é um caminho real: começa na coluna 0, acaba na
    última, avança só em 4 direções, não pisa -1 e o seu máximo é o perigo."""
    if percurso[0][1] != 0 or percurso[-1][1] != len(matriz[0]) - 1:
        return False
    maximo = 0
    for k in range(len(percurso)):
        r, c = percurso[k]
        if matriz[r][c] == -1:
            return False
        if matriz[r][c] > maximo:
            maximo = matriz[r][c]
        if k > 0:
            ar, ac = percurso[k - 1]
            if abs(r - ar) + abs(c - ac) != 1:   # tem de ser vizinha direta
                return False
    return maximo == perigo


def probar_lim_movimentos():
    """Verifica quais as células alcançáveis para cada limite."""

    # Limite 4: nenhuma célula tem valor <= 4
    assert lim_movimentos(MATRIZ_3X3, 4) == {}

    # Limite 7: só o 5 da coluna 0 (o 8 e o 50 passam do limite)
    assert lim_movimentos(MATRIZ_3X3, 7) == {(0, 0): None}

    # Limite 9: células alcançadas e de onde vieram
    utilizada = lim_movimentos(MATRIZ_3X3, 9)
    assert set(utilizada.keys()) == {(0, 0), (1, 0), (1, 1), (1, 2), (0, 2), (2, 2)}
    assert utilizada[(1, 1)] == (1, 0)
    assert utilizada[(1, 0)] is None

    # Só 4 direções: a diagonal não liga (0,0) a (1,1)
    m = [[5, -1],
         [-1, 5]]
    assert lim_movimentos(m, 5) == {(0, 0): None}

    # As células -1 nunca são usadas, mesmo com limite enorme
    m = [[1, -1, 1]]
    assert lim_movimentos(m, 100) == {(0, 0): None}

    print("lim_movimentos: Certo")


def probar_percurso_correto():
    """Verifica que o percurso sai do início para o fim."""
    utilizada = {(0, 0): None, (1, 0): None, (1, 1): (1, 0),
                 (1, 2): (1, 1), (0, 2): (1, 2), (2, 2): (1, 2)}

    assert percurso_correto(utilizada, (0, 2)) == [(1, 0), (1, 1), (1, 2), (0, 2)]
    assert percurso_correto(utilizada, (2, 2)) == [(1, 0), (1, 1), (1, 2), (2, 2)]

    # Destino que já é ponto de partida: percurso de uma só célula
    assert percurso_correto(utilizada, (1, 0)) == [(1, 0)]

    print("percurso_correto: Certo")


def probar_encontrar_caminho():
    """Verifica o perigo mínimo, os desempates e os casos sem travessia."""
    # Caso 1: matriz 3x3 -> perigo 9, termina em (0, 2) (linha mais pequena)
    perigo, percurso = encontrar_caminho(MATRIZ_3X3)
    assert perigo == 9
    assert percurso[-1] == (0, 2)
    assert rota_valida(MATRIZ_3X3, percurso, perigo)

    # Caso 2: o perigo é o MÁXIMO e não a soma
    # Linha de cima: 10,10,10,10,90 (soma 130, perigo 90)
    # Linha de baixo: 40 x5 (soma 200, perigo 40) -> ganha a de baixo
    m = [[10, 10, 10, 10, 90],
         [40, 40, 40, 40, 40]]
    perigo, percurso = encontrar_caminho(m)
    assert perigo == 40
    assert percurso[-1] == (1, 4)
    assert rota_valida(m, percurso, perigo)

    # Caso 3: empate -> termina na linha mais pequena da última coluna
    m = [[2, 2],
         [2, 2]]
    perigo, percurso = encontrar_caminho(m)
    assert perigo == 2
    assert percurso[-1] == (0, 1)

    # Caso 4: é preciso contornar um -1
    m = [[1, -1, 1],
         [1, 5, 1]]
    perigo, percurso = encontrar_caminho(m)
    assert perigo == 5
    assert percurso[-1] == (0, 2)
    assert rota_valida(m, percurso, perigo)

    # Caso 5: muro de -1 -> não há travessia
    assert encontrar_caminho([[1, -1, 1]]) == (None, None)
    assert encontrar_caminho([[1, -1, 1],
                              [1, -1, 1]]) == (None, None)

    # Caso 6: só diagonal -> não há travessia (4 direções)
    assert encontrar_caminho([[5, -1],
                             [-1, 5]]) == (None, None)

    # Caso 7: matriz só com -1
    assert encontrar_caminho([[-1, -1],
                              [-1, -1]]) == (None, None)

    # Caso 8: uma só coluna (a coluna 0 é também a última)
    perigo, percurso = encontrar_caminho([[3], [7]])
    assert perigo == 3 and percurso == [(0, 0)]

    # Caso 9: Valbom -> perigo 77, termina em (4, 7)
    resultado = Load(str(PASTA_PROJETO / "dados" / "Valbom.txt"))
    matriz = resultado[3]
    perigo, percurso = encontrar_caminho(matriz)
    assert perigo == 77
    assert percurso[-1] == (4, 7)
    assert rota_valida(matriz, percurso, perigo)

    print("encontrar_caminho: Certo")


def probar_matriz_nao_alterada():
    """A tarefa 15 só lê a matriz: não a pode modificar."""
    copia = [linha[:] for linha in MATRIZ_3X3]
    encontrar_caminho(MATRIZ_3X3)
    assert MATRIZ_3X3 == copia
    print("matriz não alterada: Certo")


probar_lim_movimentos()
probar_percurso_correto()
probar_encontrar_caminho()
probar_matriz_nao_alterada()
print("Todos os testes passaram.")