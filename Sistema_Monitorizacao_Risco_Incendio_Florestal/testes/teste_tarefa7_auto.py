"""Testes automáticos tarefa 7"""

# Importar ferramentas para trabalhar com caminhos e pastas.
from pathlib import Path
import sys

# Obter o caminho da pasta principal do projeto e adicioná-lo ao Python.
pasta_projeto = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(pasta_projeto))

# Importar as funções da tarefa 1 e 7 que não usam input().
from funcoes.ficheiros import Load
from funcoes.analise import media_janela, localizar_torre


def probar_media_janela():
    """Verifica o cálculo da média e que as células -1 são ignoradas."""
    m = [[10, 20, -1],
         [30, -1, 40],
         [-1, -1, -1]]

#O Assets é utilizado de forma a que, se for verdadeiro, exiba a mensagem abaixo, mas, se for falso, o programa pare.
    # Janela 3x3 completa: (10 + 20 + 30 + 40) / 4 = 25
    assert media_janela(m, 0, 0, 3) == 25

    # Janela 1x1 sobre uma célula normal
    assert media_janela(m, 0, 1, 1) == 20

    # Janela 1x1 sobre uma célula -1: não há células combustíveis
    assert media_janela(m, 2, 0, 1) is None

    print("media_janela: certo")


def probar_localizar_torre():
    """Verifica a melhor janela, os desempates e o centro."""
    # Caso 1: Valbom com K = 3 (carregada do ficheiro)
    filename = pasta_projeto / "dados" / "Valbom.txt"
    resultado = Load(str(filename))
    matriz = resultado[3]
    assert localizar_torre(matriz, 3) == ((1, 5), 78.11)

    # Caso 2: empate entre janelas lado a lado -> ganha a mais a oeste
    m = [[5, 5, 5, 5],
         [5, 5, 5, 5],
         [5, 5, 5, 5]]
    pos, media = localizar_torre(m, 3)
    assert pos == (1, 1) and media == 5

    # Caso 3: empate entre janelas norte/sul -> ganha a mais a norte
    m = [[5, 5, 5],
         [5, 5, 5],
         [5, 5, 5],
         [5, 5, 5]]
    pos, media = localizar_torre(m, 3)
    assert pos == (1, 1)

    # Caso 4: nenhuma janela válida (tudo -1)
    m = [[-1, -1],
        [-1, -1]]
    assert localizar_torre(m, 1) == (None, None)

    # Caso 5: o centro da janela (K = 1 e K = 5)
    m = [[1, 2, 3, 4, 5],
         [1, 2, 3, 4, 5],
         [1, 2, 3, 4, 5],
         [1, 2, 3, 4, 5],
         [1, 2, 3, 4, 100]]
    pos, media = localizar_torre(m, 1)
    assert pos == (4, 4) and media == 100
    pos, media = localizar_torre(m, 5)
    assert pos == (2, 2)

    print("localizar_torre: certo")


probar_media_janela()
probar_localizar_torre()
print("Todos os testes passaram.")