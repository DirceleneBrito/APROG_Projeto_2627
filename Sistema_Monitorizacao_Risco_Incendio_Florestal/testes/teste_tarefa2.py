# Importo ferramentas para localizar a pasta principal do projeto
import sys
from pathlib import Path

# Localizo a pasta principal do projeto
pasta_projeto = Path(__file__).resolve().parents[1]

# Adiciono a pasta principal ao caminho de pesquisa
sys.path.append(str(pasta_projeto))

# Importo a funcao de a tarefa 1 e 2
from funcoes.ficheiros import Load
from funcoes.matriz import mostrar_matriz

# Exercício de carregar um ficheiro
print("\n Matriz Importada")

# Indico o caminho do ficheiro Valbom.txt
filename = pasta_projeto / "dados" / "Valbom.txt"

# Verifico se o ficheiro existe
print("Ficheiro encontrado:", filename.exists())

# Carrego os datos do archivo en resultado
resultado = Load(str(filename))

#Este bloco serve para separar os dados relativos à hora, ao nome e aos dados, e deixar apenas a matriz
if resultado is not None:
    matriz = resultado[3]
    mostrar_matriz(matriz)
else:
    print("No fue posible cargar la matriz.")

# Exercício de uma matriz vazia
print ("\n Matriz vazia")

# Matriz sin valores
matriz_vazia = []
mostrar_matriz(matriz_vazia)

# Exercicio de uma matriz com linhas vazias
print ("\n Matriz linha vazia")

# Matriz com duas linhas vazias e sem columnas
matriz_linha_vazia = [[],[]]
mostrar_matriz (matriz_linha_vazia)

# Exercicio de uma Matriz invalida
print ("\n Matriz invalida")

#Esta é uma matriz que não contém valores válidos.
matriz_invalida = None

if matriz_invalida is None:
    print("Não existe uma matriz válida")
else:
    mostrar_matriz(matriz_invalida)
      