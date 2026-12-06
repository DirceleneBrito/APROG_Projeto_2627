
"""Testes da tarefa 5 usando a matriz de Valbom."""

# Importar ferramentas para trabalhar com caminhos e pastas.
from pathlib import Path
import sys

# Obter o caminho da pasta principal do projeto.
PASTA_PROJETO = Path(__file__).resolve().parents[1]

# Adicionar a pasta do projeto ao caminho de pesquisa do Python.
sys.path.insert(0, str(PASTA_PROJETO))

# Importar a função Load da tarefa 1.
from funcoes.ficheiros import Load

# Importar a função de estatísticas da tarefa 5.
from funcoes.estatisticas import calcular_estatisticas


# Localizar o ficheiro Valbom.txt dentro da pasta dados.
FICHEIRO_VALBOM = PASTA_PROJETO / "dados" / "Valbom.txt"


def testar_tarefa5_valbom():
    """Testa a tarefa 5 utilizando a matriz carregada pela tarefa 1."""

    # Carregar os dados através da função Load da tarefa 1.
    dados = Load(str(FICHEIRO_VALBOM))

    # Verificar se o ficheiro foi carregado corretamente.
    assert dados is not None, "Erro ao carregar o ficheiro Valbom.txt."

    # Separar os dados devolvidos pela função Load.
    regiao, data, hora, matriz = dados

    # Calcular as estatísticas utilizando a matriz carregada.
    resultado = calcular_estatisticas(matriz)

    # Definir os resultados que esperamos obter.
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

    # Comparar os resultados obtidos com os resultados esperados.
    assert resultado == esperado, (
        f"Resultado incorreto.\n"
        f"Obtido: {resultado}\n"
        f"Esperado: {esperado}"
    )

    # Apresentar uma mensagem de sucesso.
    print("Teste da tarefa 5 com Valbom: PASSOU")

    # Mostrar os dados da medição carregada.
    print("Região:", regiao)
    print("Data:", data)
    print("Hora:", hora)

    # Mostrar as percentagens calculadas.
    print("Percentagens:", resultado["percentagens"])

    # Mostrar a média com duas casas decimais.
    print("Média:", f'{resultado["media"]:.2f}')

    # Mostrar o valor máximo encontrado.
    print("Máximo:", resultado["maximo"])

    # Mostrar a posição do máximo (linha, coluna).
    print("Posição do máximo:", resultado["posicao_maximo"])


# Verificar se este ficheiro está a ser executado diretamente.
if __name__ == "__main__":

    # Executar o teste da tarefa 5.
    testar_tarefa5_valbom()
