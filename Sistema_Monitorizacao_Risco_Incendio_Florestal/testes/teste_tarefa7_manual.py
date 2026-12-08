"""Teste manual tarefa 7"""
# Importo ferramentas para localizar a pasta principal do projeto
import sys
from pathlib import Path

# Localizo a pasta principal do projeto
pasta_projeto = Path(__file__).resolve().parents[1]

# Adicionar a pasta do projeto ao caminho de pesquisa do Python.
sys.path.insert(0, str(pasta_projeto))

#Importar as funções das tarefas 1 e 7 que utilizam o input()
from funcoes.ficheiros import Load
from funcoes.analise import torre_vigilancia

#Exercício de carregamento do ficheiro Valbom.txt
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
    torre_vigilancia(matriz)
    #Com esta linha, é possível verificar as respostas das funções pedir_k e torre_vigilância.
else:
    print("No fue posible cargar la matriz.")




