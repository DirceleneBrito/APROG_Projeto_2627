
"""
Testes da Tarefa 10 - Evolução ao longo de vários dias.

Utiliza os ficheiros medicao_1.txt, medicao_2.txt
e medicao_3.txt da pasta dados_teste_tarefa10.
"""

# Importar unittest para executar os testes.
import unittest

# Importar ferramentas para trabalhar com caminhos e pastas.
from pathlib import Path
import sys

# Obter o caminho da pasta principal do projeto.
PASTA_PROJETO = Path(__file__).resolve().parents[1]

# Importar a função que carrega os ficheiros.
from funcoes.ficheiros import Load

# Importar a função que compara duas medições.
from funcoes.estatisticas import comparar_medicoes

# Importar a função que analisa a evolução de vários dias.
from funcoes.ficheiros import evolucao_varios_dias


class TestarCompararMedicoes(unittest.TestCase):
    """Testes da comparação entre medições."""

    def test_comparar_medicoes(self):
        """Compara as três medições existentes na pasta."""

        # Carregar os três ficheiros.
        medicao_1 = Load("dados_teste_tarefa10/medicao_1.txt")
        medicao_2 = Load("dados_teste_tarefa10/medicao_2.txt")
        medicao_3 = Load("dados_teste_tarefa10/medicao_3.txt")

        # Verificar se os ficheiros foram carregados corretamente.
        self.assertIsNotNone(medicao_1)
        self.assertIsNotNone(medicao_2)
        self.assertIsNotNone(medicao_3)

        # Obter as matrizes de cada medição.
        matriz_1 = medicao_1[3]
        matriz_2 = medicao_2[3]
        matriz_3 = medicao_3[3]

        # Comparar a primeira medição com a segunda.
        resultado_1 = comparar_medicoes(matriz_1, matriz_2)

        # Comparar a segunda medição com a terceira.
        resultado_2 = comparar_medicoes(matriz_2, matriz_3)

        # Verificar se as percentagens de alteração foram calculadas.
        self.assertIn("percentagem_alteracao", resultado_1)
        self.assertIn("percentagem_alteracao", resultado_2)

        # Verificar se foram identificados os maiores aumentos.
        self.assertIn("maiores_aumentos", resultado_1)
        self.assertIn("maiores_aumentos", resultado_2)


class TestarEvolucaoVariosDias(unittest.TestCase):
    """Teste da evolução das três medições."""

    def test_evolucao(self):
        """Verifica se a análise dos três ficheiros é executada."""

        # Executar a análise da evolução utilizando a pasta
        # que contém as três medições.
        # Se ocorrer um erro durante a execução, o teste falha.
        evolucao_varios_dias("dados_teste_tarefa10")


# Executar todos os testes.
if __name__ == "__main__":
    unittest.main(verbosity=2)
