
"""
Menu principal e ligação entre as tarefas já implementadas
do Sistema de Monitorização do Risco de Incêndios Florestais.
"""

# Importa Path para localizar a pasta principal do projeto
# e construir o caminho até ao ficheiro de dados.
from pathlib import Path

# Importa a função Load, responsável pela Tarefa 1:
# carregar os dados de um ficheiro.
from funcoes.ficheiros import Load

# Importa a função mostrar_matriz, responsável pela Tarefa 2:
# apresentar a matriz no ecrã.
from funcoes.matriz import mostrar_matriz

# Importa a função ajustar_matriz e criar_mapa_risco, responsáveis pela Tarefa 4:
# ajustar matriz segundo a percentagem meteorológica.
from funcoes.matriz import ajustar_matriz, criar_mapa_risco

def mostrar_menu():
    """
    Apresenta as opções das tarefas que já estão implementadas.
    """

    print("\n===== Monitorização do Risco de Incêndios Florestais =====")
    print("1 - Carregar ficheiro")
    print("2 - Mostrar matriz")
    print("3 - Ajustar a matriz")
    print("0 - Sair")


def executar_menu(estado):
    """
    Executa o menu principal.

    O parâmetro estado é um dicionário que permite guardar
    e partilhar os dados carregados entre as diferentes tarefas.
    """

    # Inicializa a opção com -1 para garantir que o ciclo começa.
    opcao = -1

    # O menu continua a aparecer enquanto o utilizador
    # não escolher a opção 0.
    while opcao != 0:

        # Apresenta as opções disponíveis.
        mostrar_menu()

        # Tenta ler a opção introduzida pelo utilizador.
        try:
            opcao = int(input("\nEscolha uma opção: "))

        # Se o utilizador introduzir texto em vez de um número,
        # apresenta uma mensagem de erro e volta ao menu.
        except ValueError:
            print("Opção inválida. Introduza um número.")
            continue

        # OPÇÃO 0 - Sair do programa.
        if opcao == 0:
            print("\nPrograma terminado.")

        # OPÇÃO 1 - Tarefa 1: Carregar ficheiro.
        elif opcao == 1:

            # Localiza a pasta principal do projeto.
            # __file__ representa o caminho deste ficheiro (menu.py).
            # parents[1] permite chegar à pasta principal do projeto.
            pasta_projeto = Path(__file__).resolve().parents[1]

            # Constrói o caminho até ao ficheiro de dados.
            ficheiro = pasta_projeto / "dados" / "Valbom.txt"

            # Chama a função Load para carregar os dados.
            # O resultado contém a região, a data, a hora e a matriz.
            resultado = Load(str(ficheiro))

            # Verifica se o carregamento foi realizado com sucesso.
            # Se resultado for None, significa que ocorreu um erro.
            if resultado is not None:

                # Guarda cada informação no dicionário estado.
                # Assim, os dados ficam disponíveis para outras tarefas.
                estado["regiao"] = resultado[0]
                estado["data"] = resultado[1]
                estado["hora"] = resultado[2]
                estado["matriz"] = resultado[3]

                print("\nFicheiro carregado com sucesso.")

        # OPÇÃO 2 - Tarefa 2: Mostrar matriz.
        elif opcao == 2:

            # Antes de apresentar a matriz, verifica se existe
            # alguma matriz carregada no dicionário estado.
            if estado["matriz"] is None:

                # Se ainda não foi carregado nenhum ficheiro,
                # informa o utilizador de que deve fazê-lo primeiro.
                print("É necessário carregar primeiro um ficheiro.")

            else:

                # Se existir uma matriz carregada,
                # apresenta-a através da função mostrar_matriz.
                print("\nMatriz carregada:")
                mostrar_matriz(estado["matriz"])
        
        # OPÇÃO 3 - Tarefa 4: Ajustar matriz segundo a percentagem meteorológica.
        elif opcao == 3:
            if estado["matriz"] is None:
                print("É necessário carregar primeiro um ficheiro.")
                continue

            try:
                percentagem = float(input("Introduza a percentagem de ajuste: "))
            except ValueError:
                print("Percentagem inválida. Introduza um número.")
                continue

            estado["matriz"] = ajustar_matriz(estado["matriz"], percentagem)
            print("\nMatriz ajustada:")
            mostrar_matriz(estado["matriz"])
            print("\nMapa de risco atualizado:")
            print(criar_mapa_risco(estado["matriz"]))
        # Qualquer número diferente de 0, 1, 2 ou 3 é inválido.
        else:
            print("Opção inválida. Escolha 0, 1, 2 ou 3.")
