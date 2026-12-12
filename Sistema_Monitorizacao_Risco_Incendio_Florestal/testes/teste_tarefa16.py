
"""
Ficheiro de testes automáticos da Tarefa 16.

Objetivo:
Testar a função testar_faixa(), verificando se uma faixa
de contenção consegue proteger uma aldeia da propagação
de um incêndio.

Os testes utilizam os dados reais do ficheiro Valbom.txt.
"""

# Importar unittest para criar e executar testes automáticos.
import unittest

# Importar Path para construir caminhos de ficheiros.
from pathlib import Path

# Importar deepcopy para criar uma cópia independente da matriz.
from copy import deepcopy

# Importar a função responsável por carregar os dados.
from funcoes.ficheiros import Load

# Importar a função que será testada na Tarefa 16.
from funcoes.incendio import testar_faixa


class TestarFaixaContencao(unittest.TestCase):
    """
    Classe que contém os testes da função testar_faixa().
    """

    @classmethod
    def setUpClass(cls):
        """
        Este método é executado apenas uma vez antes de todos
        os testes da classe.

        A sua função é carregar a matriz do ficheiro Valbom.txt
        e preparar os dados que serão utilizados nos testes.
        """

        # Descobrir automaticamente a pasta principal do projeto.
        # O ficheiro de teste está dentro da pasta "testes".
        pasta_projeto = Path(__file__).resolve().parents[1]

        # Construir o caminho completo até ao ficheiro Valbom.txt.
        caminho = pasta_projeto / "dados" / "Valbom.txt"

        # Verificar se o ficheiro existe antes de o tentar carregar.
        if not caminho.is_file():
            raise FileNotFoundError(
                f"Não foi encontrado o ficheiro: {caminho}"
            )

        # Carregar os dados do ficheiro Valbom.
        resultado = Load(str(caminho))

        # Guardar a matriz carregada.
        # Neste projeto, a matriz encontra-se na posição 3
        # da informação devolvida pela função Load.
        cls.matriz = resultado[3]

        # Criar uma cópia independente da matriz original.
        # Isto permite verificar posteriormente se a função
        # testar_faixa() altera indevidamente os dados originais.
        cls.matriz_original = deepcopy(cls.matriz)

        # Definir a faixa de contenção:
        # "C" significa coluna e 3 corresponde ao índice da coluna.
        cls.faixa = ("C", 3)

        # Definir as coordenadas da célula onde começa o incêndio.
        # O primeiro valor representa a linha e o segundo a coluna.
        cls.ignicao = (2, 4)

        # Definir as coordenadas da aldeia que pretendemos proteger.
        cls.aldeia = (2, 2)

        # Definir a direção do vento.
        cls.vento = "E"

    def test_carregamento_valbom(self):
        """
        Teste 1:
        Verificar se a matriz do ficheiro Valbom foi carregada
        corretamente e se apresenta as dimensões esperadas.
        """

        # Confirmar que a matriz não está vazia.
        self.assertIsNotNone(self.matriz)

        # Confirmar que a matriz possui 6 linhas.
        self.assertEqual(len(self.matriz), 6)

        # Confirmar que cada linha possui 8 colunas.
        self.assertEqual(len(self.matriz[0]), 8)

    def test_aldeia_arde_sem_faixa(self):
        """
        Teste 2:
        Verificar se a aldeia é atingida pelo incêndio
        quando não existe uma faixa de contenção.
        """

        # Executar a função testar_faixa() com os dados de Valbom.
        resultado = testar_faixa(
            self.matriz,
            self.faixa,
            self.ignicao,
            self.aldeia,
            self.vento
        )

        # Confirmar que a aldeia arde na simulação sem faixa.
        self.assertTrue(resultado["aldeia_arde_sem"])

    def test_aldeia_nao_arde_com_faixa(self):
        """
        Teste 3:
        Verificar se a faixa de contenção impede que o incêndio
        chegue à aldeia.
        """

        # Executar a simulação com e sem a faixa de contenção.
        resultado = testar_faixa(
            self.matriz,
            self.faixa,
            self.ignicao,
            self.aldeia,
            self.vento
        )

        # Confirmar que a aldeia não arde na simulação com faixa.
        self.assertFalse(resultado["aldeia_arde_com"])

    def test_conclusao_final(self):
        """
        Teste 4:
        Verificar se a função apresenta a conclusão correta
        quando a faixa de contenção protege a aldeia.
        """

        # Executar a função com os dados definidos.
        resultado = testar_faixa(
            self.matriz,
            self.faixa,
            self.ignicao,
            self.aldeia,
            self.vento
        )

        # Confirmar que a conclusão indica que a aldeia está protegida.
        self.assertIn(
            "A faixa de contenção protege a aldeia",
            resultado["conclusao"]
        )

    def test_matriz_original_inalterada(self):
        """
        Teste 5:
        Verificar se a função testar_faixa() mantém a matriz
        original de Valbom sem alterações.
        """

        # Executar a função que será testada.
        testar_faixa(
            self.matriz,
            self.faixa,
            self.ignicao,
            self.aldeia,
            self.vento
        )

        # Comparar a matriz atual com a cópia criada inicialmente.
        # As duas matrizes devem ser iguais.
        self.assertEqual(self.matriz, self.matriz_original)

    def test_faixa_nao_pode_cobrir_ignicao(self):
        """
        Teste 6:
        Verificar se a função rejeita uma faixa de contenção
        colocada na mesma coluna da ignição.
        """

        # assertRaises verifica se a execução provoca ValueError.
        with self.assertRaises(ValueError):

            # A ignição está na coluna 4.
            # Por isso, uma faixa na coluna 4 não é permitida.
            testar_faixa(
                self.matriz,
                ("C", 4),
                self.ignicao,
                self.aldeia,
                self.vento
            )

    def test_faixa_nao_pode_cobrir_aldeia(self):
        """
        Teste adicional:
        Verificar se a função rejeita uma faixa de contenção
        colocada na mesma coluna da aldeia.
        """

        # Esperar que a função provoque um erro ValueError.
        with self.assertRaises(ValueError):

            # A aldeia está na coluna 2.
            # Por isso, uma faixa na coluna 2 não é permitida.
            testar_faixa(
                self.matriz,
                ("C", 2),
                self.ignicao,
                self.aldeia,
                self.vento
            )


# Este bloco só é executado quando o ficheiro é executado diretamente.
if __name__ == "__main__":

    # Executar todos os testes e apresentar os resultados
    # com uma descrição detalhada de cada teste.
    unittest.main(verbosity=2)
