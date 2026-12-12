#mesmo formato do ficheiro de teste da tarefa 3

from pathlib import Path
import sys

# Obtém a pasta principal do projeto, um nível acima de testes.
pasta_projeto = Path(__file__).resolve().parent.parent

# Permite importar funcoes ao executar diretamente este teste.
sys.path.insert(0, str(pasta_projeto))

# Importa as funções já existentes, sem as voltar a definir.
from funcoes.ficheiros import Load
from funcoes.incendio import propagar_um_passo, simular_incendio

def testar_tarefa9():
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

    ignition = (2,4) #Input exemplo tarefa 9

    wind = "E" #Input exemplo tarefa 9

    print(simular_incendio(matriz, ignition, wind))
    
if __name__ == "__main__":
    testar_tarefa9()