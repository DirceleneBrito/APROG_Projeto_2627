
"""Testes da tarefa 5 com a matriz original e ajustada de Valbom."""

# Importar ferramentas para trabalhar com caminhos e pastas.
from pathlib import Path
import sys

# Obter o caminho da pasta principal do projeto.
PASTA_PROJETO = Path(__file__).resolve().parents[1]

# Adicionar a pasta do projeto ao caminho de pesquisa do Python.
sys.path.insert(0, str(PASTA_PROJETO))

# Importar a função Load da tarefa 1.
from funcoes.ficheiros import Load

# Importar a função ajustar_matriz da tarefa 4.
from funcoes.matriz import ajustar_matriz

# Importar a função de estatísticas da tarefa 5.
from funcoes.estatisticas import calcular_estatisticas


# Localizar o ficheiro Valbom.txt dentro da pasta dados.
FICHEIRO_VALBOM = PASTA_PROJETO / "dados" / "Valbom.txt"


def testar_tarefa5_original():
    """Testa as estatísticas utilizando a matriz original."""

    # Carregar os dados através da função Load da tarefa 1.
    dados = Load(str(FICHEIRO_VALBOM))

    # Verificar se o ficheiro foi carregado corretamente.
    assert dados is not None, "Erro ao carregar o ficheiro Valbom.txt."

    # Separar os dados devolvidos pela função Load.
    regiao, data, hora, matriz = dados

    # Calcular as estatísticas da matriz original.
    resultado = calcular_estatisticas(matriz)

    # Definir os resultados esperados.
    esperado = {
        "percentagens": {
            "L": 30.0,
            "M": 20.0,
            "H": 10.0,
            "V": 25.0,
            "X": 15.0
        },
        "media": 44.2,
        "maximo": 90,
        "posicao_maximo": (1, 5)
    }

    # Comparar os resultados obtidos com os esperados.
    assert resultado == esperado, (
        f"Resultado incorreto na matriz original.\n"
        f"Obtido: {resultado}\n"
        f"Esperado: {esperado}"
    )

    print("\nTeste da matriz original: PASSOU")

    # Mostrar os dados da medição carregada.
    print("Região:", regiao)
    print("Data:", data)
    print("Hora:", hora)

    # Mostrar os resultados das estatísticas.
    print("Percentagens:", resultado["percentagens"])
    print("Média:", f'{resultado["media"]:.2f}')
    print("Máximo:", resultado["maximo"])
    print("Posição do máximo:", resultado["posicao_maximo"])

    return matriz


def testar_tarefa5_apos_ajuste(matriz_original):
    """Testa as estatísticas depois de aplicar a tarefa 4."""

    # Definir a percentagem de ajuste meteorológico.
    percentagem = 10

    # Aplicar a tarefa 4 à matriz original.
    matriz_ajustada = ajustar_matriz(matriz_original, percentagem)

    # Calcular as estatísticas da matriz ajustada.
    resultado = calcular_estatisticas(matriz_ajustada)

    # Definir os resultados esperados após o ajuste de 10%.
    esperado = {
        "percentagens": {
            "L": 25.0,
            "M": 22.5,
            "H": 7.5,
            "V": 20.0,
            "X": 25.0
        },
        "media": 48.73,
        "maximo": 99,
        "posicao_maximo": (1, 5)
    }

    # Comparar os resultados obtidos com os esperados.
    assert resultado == esperado, (
        f"Resultado incorreto após o ajuste.\n"
        f"Obtido: {resultado}\n"
        f"Esperado: {esperado}"
    )

    # Confirmar que a matriz original não foi alterada.
    assert matriz_original[1][5] == 90, (
        "A matriz original foi alterada pela tarefa 4."
    )

    print("\nTeste da tarefa 5 após ajuste de 10%: PASSOU")

    # Mostrar os resultados das estatísticas após o ajuste.
    print("Percentagens:", resultado["percentagens"])
    print("Média:", f'{resultado["media"]:.2f}')
    print("Máximo:", resultado["maximo"])
    print("Posição do máximo:", resultado["posicao_maximo"])


# Verificar se este ficheiro está a ser executado diretamente.
if __name__ == "__main__":

    # Testar primeiro a matriz original.
    matriz = testar_tarefa5_original()

    # Testar depois a matriz ajustada pela tarefa 4.
    testar_tarefa5_apos_ajuste(matriz)

    print("\nTodos os testes da tarefa 5 foram concluídos com sucesso!")
