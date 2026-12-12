from pathlib import Path
import sys

# Obtém a pasta principal do projeto, um nível acima de testes.
pasta_projeto = Path(__file__).resolve().parent.parent

# Permite importar funcoes ao executar diretamente este teste.
sys.path.insert(0, str(pasta_projeto))

# Importa as funções já existentes, sem as voltar a definir.
from funcoes.estatisticas import calcular_estatisticas
from funcoes.matriz import texto_cel, criar_mapa_risco, classificar_valor, mostrar_matriz
from funcoes.relatorio import escrever_relatorio
from funcoes.ficheiros import Load

def testar_tarefa13():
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

    #dados[0] -> regiao; dados[1] -> data; dados[2] -> hora

    regiao = dados[0]
    data = dados[1]
    hora = dados[2]

    #dados de estatistica
    estatistica = calcular_estatisticas(matriz)

    file_name = "example_report.txt" #input do exemplo 13

    # Imprime diretamente o resultado devolvido pela tua função.
    relatorio = escrever_relatorio(file_name, regiao, data, hora, matriz, estatistica)

    print(relatorio)


if __name__ == "__main__":
    testar_tarefa13()

