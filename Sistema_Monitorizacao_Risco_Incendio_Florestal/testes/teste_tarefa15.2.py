"""Teste manual da tarefa 15: comparar a saída com o enunciado."""

from pathlib import Path
import sys

PASTA_PROJETO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PASTA_PROJETO))

from funcoes.ficheiros import Load
from funcoes.percursos import caminho_mais_seguro

# Caso 1: Valbom
resultado = Load(str(PASTA_PROJETO / "dados" / "Valbom.txt"))
if resultado is not None:
    caminho_mais_seguro(resultado[3])
else:
    print("Nao e possibel carregar a matriz.")

# Caso 2: matriz 3x3
print()
caminho_mais_seguro([[5, 90, 5], [8, 7, 9], [50, 60, 6]])

# Caso 3: sem travessia
print()
caminho_mais_seguro([[1, -1, 1]])