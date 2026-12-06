from pathlib import Path
import sys

# Obtém a pasta principal do projeto, um nível acima de testes.
pasta_projeto = Path(__file__).resolve().parent.parent

# Permite importar funcoes ao executar diretamente este teste.
sys.path.insert(0, str(pasta_projeto))

# Importa as funções já existentes, sem as voltar a definir.
from funcoes.ficheiros import Load
from funcoes.matriz import classificar_valor, criar_mapa_risco


def testar_tarefa3():
    # O ficheiro de dados está numa pasta diferente da pasta do teste.
    caminho_ficheiro = pasta_projeto / "dados" / "Valbom.txt"

    # A função do Carlos lê o ficheiro e devolve os dados carregados.
    dados = Load(str(caminho_ficheiro))

    # Se o carregamento falhar, não tenta criar o mapa.
    if dados is None:
        print("Não foi possível carregar o ficheiro Valbom.txt.")
        return

    # Load devolve (region, date, time, matrix).
    # O quarto elemento, de índice 3, é a matriz como lista de listas.
    matriz = dados[3]

    # criar_mapa_risco chama classificar_Valor para cada valor.
    # A versão utilizada deve devolver o mapa como texto com várias linhas.
    mapa_risco = criar_mapa_risco(matriz)

    # Imprime diretamente o resultado devolvido pela tua função.
    print(mapa_risco)


if __name__ == "__main__":
    testar_tarefa3()

