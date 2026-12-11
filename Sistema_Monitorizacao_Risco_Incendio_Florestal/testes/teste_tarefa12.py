
"""
Testes da Tarefa 12 - Grupos de combustível.

Utiliza o ficheiro Valbom.txt para testar:
1. O carregamento da matriz.
2. A identificação dos grupos de combustível.
3. O número de grupos encontrados.
4. A ordenação decrescente dos tamanhos.
5. A identificação do maior grupo.
"""

# Importar unittest para executar os testes automáticos.
import unittest

# Importar Path para construir o caminho do ficheiro.
from pathlib import Path

# Importar a função que carrega os dados do ficheiro.
from funcoes.ficheiros import Load

# Importar a função que identifica os grupos de combustível.
from funcoes.analise import encontrar_grupos


class TestarGruposCombustivel(unittest.TestCase):
    """Testes dos grupos de combustível utilizando Valbom.txt."""

    def test_carregar_valbom(self):
        """Verifica se o ficheiro Valbom.txt é carregado corretamente."""

        # Obter o caminho da pasta principal do projeto.
        pasta_projeto = Path(__file__).resolve().parents[1]

        # Construir o caminho do ficheiro Valbom.txt.
        caminho = pasta_projeto / "dados" / "Valbom.txt"

        # Carregar os dados do ficheiro.
        dados = Load(str(caminho))

        # Verificar se o ficheiro foi carregado.
        self.assertIsNotNone(dados)

        # Verificar se existe uma matriz nos dados carregados.
        self.assertIsNotNone(dados[3])

    def test_encontrar_grupos_valbom(self):
        """Verifica a identificação dos grupos na matriz de Valbom."""

        # Obter o caminho da pasta principal do projeto.
        pasta_projeto = Path(__file__).resolve().parents[1]

        # Construir o caminho do ficheiro Valbom.txt.
        caminho = pasta_projeto / "dados" / "Valbom.txt"

        # Carregar os dados do ficheiro.
        dados = Load(str(caminho))

        # Obter a matriz de valores.
        matriz = dados[3]

        # Procurar os grupos com nível limite M.
        resultado = encontrar_grupos(matriz, "M")

        # Verificar se a função devolveu um resultado.
        self.assertIsNotNone(resultado)

        # Verificar se o número de grupos é um número inteiro.
        self.assertIsInstance(resultado["numero_grupos"], int)

        # Verificar se os tamanhos são apresentados numa lista.
        self.assertIsInstance(resultado["tamanhos"], list)

        # Verificar se os tamanhos estão por ordem decrescente.
        self.assertEqual(
            resultado["tamanhos"],
            sorted(resultado["tamanhos"], reverse=True)
        )

        # Verificar se o número de grupos corresponde
        # à quantidade de tamanhos apresentados.
        self.assertEqual(
            resultado["numero_grupos"],
            len(resultado["tamanhos"])
        )

        # Verificar se o maior grupo corresponde ao primeiro
        # tamanho da lista ordenada.
        if resultado["numero_grupos"] > 0:

            self.assertEqual(
                resultado["maior_tamanho"],
                resultado["tamanhos"][0]
            )

            # Obter a posição da primeira célula do maior grupo.
            linha, coluna = resultado["primeira_celula_maior"]

            # Verificar se a posição pertence à matriz.
            self.assertTrue(0 <= linha < len(matriz))
            self.assertTrue(0 <= coluna < len(matriz[linha]))

        else:
            # Se não existirem grupos, o tamanho máximo deve ser zero.
            self.assertEqual(resultado["maior_tamanho"], 0)

            # Não deve existir uma posição para o maior grupo.
            self.assertIsNone(resultado["primeira_celula_maior"])


# Executar todos os testes.
if __name__ == "__main__":
    unittest.main(verbosity=2)
