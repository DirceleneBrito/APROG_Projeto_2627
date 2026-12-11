
"""
Testes da Tarefa 10 - Evolução ao longo de vários dias.

Testa:
1. A comparação entre duas medições.
2. O cálculo da percentagem de alterações.
3. A identificação dos maiores aumentos.
4. A ignorância das células não combustíveis.
5. A validação das dimensões das matrizes.
6. A ordenação cronológica dos ficheiros.
"""

import unittest
import tempfile
from pathlib import Path
from unittest.mock import patch
from contextlib import redirect_stdout
from io import StringIO

from funcoes.estatisticas import comparar_medicoes
from funcoes.ficheiros import evolucao_varios_dias


class TestarCompararMedicoes(unittest.TestCase):
    """Testes da função comparar_medicoes()."""

    def test_percentagem_alteracao(self):
        """Verifica se a percentagem de alterações está correta."""

        # Primeira medição.
        matriz_inicial = [
            [10, 20, -1],
            [40, 60, 80]
        ]

        # Segunda medição.
        matriz_final = [
            [20, 25, 30],
            [40, 80, 70]
        ]

        # Executa a comparação.
        resultado = comparar_medicoes(
            matriz_inicial,
            matriz_final
        )

        # Três das cinco células válidas mudaram de nível.
        self.assertEqual(
            resultado["percentagem_alteracao"],
            60.0
        )

   
    def test_ignorar_nao_combustiveis(self):
        """Verifica se as células -1 são ignoradas."""

        matriz_inicial = [
            [-1, 10],
            [20, -1]
        ]

        matriz_final = [
            [50, 20],
            [30, 80]
        ]

        resultado = comparar_medicoes(
            matriz_inicial,
            matriz_final
        )

        # Só duas células podem ser comparadas.
        # Apenas uma mudou de nível: 50%.
        self.assertEqual(
            resultado["percentagem_alteracao"],
            50.0
        )


    def test_maiores_aumentos(self):
        """Verifica se são encontrados os maiores aumentos."""

        matriz_inicial = [
            [10, 10],
            [10, 10]
        ]

        matriz_final = [
            [20, 40],
            [30, 50]
        ]

        resultado = comparar_medicoes(
            matriz_inicial,
            matriz_final
        )

        esperados = [
            (1, 1, 40),
            (0, 1, 30),
            (1, 0, 20)
        ]

        self.assertEqual(
            resultado["maiores_aumentos"],
            esperados
        )

    def test_empate_maiores_aumentos(self):
        """Verifica se os empates respeitam a ordem das linhas."""

        matriz_inicial = [
            [10, 10],
            [10, 10]
        ]

        matriz_final = [
            [20, 20],
            [20, 20]
        ]

        resultado = comparar_medicoes(
            matriz_inicial,
            matriz_final
        )

        esperados = [
            (0, 0, 10),
            (0, 1, 10),
            (1, 0, 10)
        ]

        self.assertEqual(
            resultado["maiores_aumentos"],
            esperados
        )

    def test_dimensoes_diferentes(self):
        """Verifica se matrizes com dimensões diferentes são rejeitadas."""

        matriz_inicial = [
            [10, 20],
            [30, 40]
        ]

        matriz_final = [
            [10, 20, 30],
            [40, 50, 60]
        ]

        # A comparação deve gerar um erro.
        with self.assertRaises(ValueError):
            comparar_medicoes(
                matriz_inicial,
                matriz_final
            )


class TestarEvolucaoVariosDias(unittest.TestCase):
    """Testes da função evolucao_varios_dias()."""

    def test_ordem_cronologica(self):
        """Verifica se os ficheiros são apresentados por ordem cronológica."""

        # Dados fictícios que simulam o resultado da função Load().
        dados_teste = {
            "leitura_a.txt": (
                "Valbom",
                "2026/07/15",
                "09:00",
                [[30, 40]]
            ),

            "leitura_b.txt": (
                "Valbom",
                "2026/07/14",
                "15:30",
                [[20, 30]]
            ),

            "leitura_c.txt": (
                "Valbom",
                "2026/07/14",
                "09:00",
                [[10, 20]]
            )
        }

        # Criar uma pasta temporária para os ficheiros de teste.
        with tempfile.TemporaryDirectory() as pasta_temporaria:

            # Criar os ficheiros .txt vazios.
            # O carregamento será simulado através dos dados_teste.
            for nome in dados_teste:
                caminho = Path(pasta_temporaria) / nome
                caminho.touch()

            # Simular a função Load().
            # A função devolve os dados correspondentes ao nome do ficheiro.
            def carregar_ficheiro(caminho):
                nome = Path(caminho).name
                return dados_teste[nome]

            # Capturar tudo o que a função apresenta no ecrã.
            saida = StringIO()

            with patch(
                "funcoes.ficheiros.Load",
                side_effect=carregar_ficheiro
            ):
                with redirect_stdout(saida):

                    # Executar a análise da evolução.
                    evolucao_varios_dias(pasta_temporaria)

            # Obter o texto apresentado pela função.
            texto = saida.getvalue()

            # Verificar se os ficheiros aparecem pela ordem correta.
            posicao_c = texto.find("leitura_c.txt")
            posicao_b = texto.find("leitura_b.txt")
            posicao_a = texto.find("leitura_a.txt")

            self.assertTrue(posicao_c < posicao_b < posicao_a)

    def test_dimensoes_diferentes_na_pasta(self):
        """Verifica se a função identifica ficheiros com dimensões diferentes."""

        dados_teste = {
            "leitura_a.txt": (
                "Valbom",
                "2026/07/14",
                "09:00",
                [[10, 20]]
            ),

            "leitura_b.txt": (
                "Valbom",
                "2026/07/14",
                "15:30",
                [[10, 20, 30]]
            )
        }

        # Criar uma pasta temporária.
        with tempfile.TemporaryDirectory() as pasta_temporaria:

            # Criar os ficheiros de teste.
            for nome in dados_teste:
                caminho = Path(pasta_temporaria) / nome
                caminho.touch()

            # Simular o carregamento dos ficheiros.
            def carregar_ficheiro(caminho):
                nome = Path(caminho).name
                return dados_teste[nome]

            saida = StringIO()

            with patch(
                "funcoes.ficheiros.Load",
                side_effect=carregar_ficheiro
            ):
                with redirect_stdout(saida):

                    evolucao_varios_dias(pasta_temporaria)

            # Obter o texto apresentado.
            texto = saida.getvalue()

            # Verificar se o erro foi identificado.
            self.assertIn("dimensões diferentes", texto)

            # Verificar se o nome do ficheiro foi apresentado.
            self.assertIn("leitura_b.txt", texto)


# Executar todos os testes.
if __name__ == "__main__":
    unittest.main(verbosity=2)
