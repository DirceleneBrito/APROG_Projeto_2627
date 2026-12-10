from pathlib import Path
import sys

# Obtém a pasta principal do projeto, um nível acima de testes.
pasta_projeto = Path(__file__).resolve().parent.parent

# Permite importar as funções do projeto.
sys.path.insert(0, str(pasta_projeto))

# Importa as funções já existentes.
from funcoes.ficheiros import Load
from funcoes.matriz import ajustar_matriz


# Carrega a matriz real utilizada nos testes da Tarefa 4.
dados_carregados = Load(str(pasta_projeto / "dados" / "Valbom.txt"))
assert dados_carregados is not None, "Não foi possível carregar dados/Valbom.txt."
matriz_valbom = dados_carregados[3]


def testar_ajuste_positivo_50_por_cento():
    # Resultado de referência indicado no enunciado do projeto.
    esperado = [
        [18, 27, 38, -1, 101, 132, 108, 120],
        [12, 21, 50, -1, 113, 135, 117, 113],
        [8, 17, 57, 33, 122, 128, 101, 102],
        [14, -1, -1, -1, -1, 42, -1, -1],
        [9, 20, 53, 87, 93, 116, 62, 29],
        [5, 11, 32, 66, 104, 125, 83, 39],
    ]

    resultado = ajustar_matriz(matriz_valbom, 50)
    assert resultado == esperado


def testar_ajuste_negativo():
    # Com -50%, cada célula combustível fica reduzida a metade.
    esperado = [
        [6, 9, 13, -1, 34, 44, 36, 40],
        [4, 7, 17, -1, 38, 45, 39, 38],
        [3, 6, 19, 11, 41, 43, 34, 34],
        [5, -1, -1, -1, -1, 14, -1, -1],
        [3, 7, 18, 29, 31, 39, 21, 10],
        [2, 4, 11, 22, 35, 42, 28, 13],
    ]

    resultado = ajustar_matriz(matriz_valbom, -50)
    assert resultado == esperado


def testar_ajuste_zero_por_cento():
    resultado = ajustar_matriz(matriz_valbom, 0)
    assert resultado == matriz_valbom


def testar_percentagem_decimal_e_metades_para_cima():
    # Em Valbom, 25 ajustado em 50% dá 37,5 e deve arredondar para 38.
    resultado_50 = ajustar_matriz(matriz_valbom, 50)
    assert resultado_50[0][2] == 38

    # A percentagem decimal também é aplicada a uma célula real de Valbom.
    resultado_decimal = ajustar_matriz(matriz_valbom, 12.5)
    assert resultado_decimal[0][0] == 14  # 12 * 1,125 = 13,5; arredonda para 14.


def testar_preservacao_das_celulas_nao_combustiveis():
    resultado = ajustar_matriz(matriz_valbom, 50)

    for indice_linha, linha in enumerate(matriz_valbom):
        for indice_coluna, valor in enumerate(linha):
            if valor == -1:
                assert resultado[indice_linha][indice_coluna] == -1


def testar_valores_ajustados_nao_negativos():
    # Uma redução de 200% levaria os valores abaixo de zero sem o limite da função.
    resultado = ajustar_matriz(matriz_valbom, -200)

    for linha in resultado:
        for valor in linha:
            assert valor >= 0 or valor == -1


def testar_matriz_original_nao_e_alterada():
    copia_original = [linha.copy() for linha in matriz_valbom]

    ajustar_matriz(matriz_valbom, 50)

    assert matriz_valbom == copia_original


if __name__ == "__main__":
    testar_ajuste_positivo_50_por_cento()
    testar_ajuste_negativo()
    testar_ajuste_zero_por_cento()
    testar_percentagem_decimal_e_metades_para_cima()
    testar_preservacao_das_celulas_nao_combustiveis()
    testar_valores_ajustados_nao_negativos()
    testar_matriz_original_nao_e_alterada()
    print("Todos os testes da Tarefa 4 passaram.")