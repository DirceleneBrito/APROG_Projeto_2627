"""Testes da Tarefa 11: rota de evacuação mais curta."""
import sys
import unittest
from pathlib import Path

PASTA_PROJETO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PASTA_PROJETO))

from funcoes.ficheiros import Load
from funcoes.percursos import encontrar_rota_evacuacao


class TestarRotaEvacuacao(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        caminho = PASTA_PROJETO / "dados" / "Valbom.txt"
        dados = Load(str(caminho))
        if dados is None:
            raise RuntimeError("Não foi possível carregar Valbom.txt")
        cls.valbom = dados[3]

    def test_exemplo_valbom_aldeia_interior(self):
        self.assertEqual(encontrar_rota_evacuacao(self.valbom, (2, 2)),
                         ([(2, 2), (1, 2), (0, 2)], 2))

    def test_exemplo_valbom_aldeia_na_fronteira(self):
        self.assertEqual(encontrar_rota_evacuacao(self.valbom, (5, 1)),
                         ([(5, 1)], 0))

    def test_niveis_nao_seguros_na_aldeia(self):
        for nivel in (40, 60, 80, -1):
            with self.subTest(nivel=nivel):
                self.assertIsNone(encontrar_rota_evacuacao([[nivel, 0]], (0, 0)))

    def test_sem_caminho_seguro(self):
        self.assertIsNone(encontrar_rota_evacuacao(
            [[40, 40, 40], [40, 0, 40], [40, 40, 40]], (1, 1)))

    def test_desempate_por_linha_e_coluna(self):
        # Os destinos (0, 1) e (2, 1) estão ambos a um passo.
        resultado = encontrar_rota_evacuacao([[40, 0, 40], [40, 0, 40],
                                               [40, 0, 40]], (1, 1))
        self.assertEqual(resultado, ([(1, 1), (0, 1)], 1))

    def test_usa_apenas_movimentos_ortogonais_e_rota_minima(self):
        matriz = [[40, 0, 40], [0, 0, 40], [40, 40, 40]]
        rota, passos = encontrar_rota_evacuacao(matriz, (1, 1))
        self.assertEqual(passos, len(rota) - 1)
        self.assertEqual((rota, passos), ([(1, 1), (0, 1)], 1))
        for atual, seguinte in zip(rota, rota[1:]):
            self.assertEqual(abs(atual[0] - seguinte[0]) +
                             abs(atual[1] - seguinte[1]), 1)

    def test_matriz_original_inalterada(self):
        matriz = [[0, 20, 0], [0, 0, 0]]
        original = [linha[:] for linha in matriz]
        encontrar_rota_evacuacao(matriz, (1, 1))
        self.assertEqual(matriz, original)

    def test_coordenadas_fora_dos_limites(self):
        matriz = [[0, 0], [0, 0]]
        self.assertIsNone(encontrar_rota_evacuacao(matriz, (-1, 0)))
        self.assertIsNone(encontrar_rota_evacuacao(matriz, (2, 0)))


if __name__ == "__main__":
    unittest.main(verbosity=2)
