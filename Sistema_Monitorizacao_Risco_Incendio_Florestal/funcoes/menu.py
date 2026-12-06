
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

# Importa a função calcular_estatisticas, responsável pela Tarefa 5:
# calcular percentagens, média e valor máximo.
from funcoes.estatisticas import calcular_estatisticas


def mostrar_menu():
    """
    Apresenta as opções das tarefas que já estão implementadas.
    """

    print("\n===== Monitorização do Risco de Incêndios Florestais =====")
    print("1 - Carregar ficheiro")
    print("2 - Mostrar matriz")
    print("5 - Estatísticas")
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

            # Obtém a pasta principal do projeto.
            pasta_projeto = Path(__file__).resolve().parents[1]

            # Constrói o caminho completo para Valbom.txt.
            ficheiro = pasta_projeto / "dados" / "Valbom.txt"

            # Se o ficheiro existir, tenta carregá-lo.
            if ficheiro.is_file():

                resultado = Load(str(ficheiro))

                if resultado is not None:
                    estado["regiao"] = resultado[0]
                    estado["data"] = resultado[1]
                    estado["hora"] = resultado[2]
                    estado["matriz"] = resultado[3]

                    print("\nFicheiro carregado com sucesso.")

            else:
                print("\nNão foi possível localizar Valbom.txt.")

        # OPÇÃO 2 - Tarefa 2: Mostrar matriz.
        elif opcao == 2:

            # Verifica se existe alguma matriz carregada.
            if estado["matriz"] is None:

                # Se ainda não foi carregado nenhum ficheiro,
                # informa o utilizador de que deve fazê-lo primeiro.
                print("É necessário carregar primeiro um ficheiro.")

            else:

                # Apresenta a matriz através da função mostrar_matriz.
                print("\nMatriz carregada:")
                mostrar_matriz(estado["matriz"])

        # OPÇÃO 5 - Tarefa 5: Estatísticas.
        elif opcao == 5:

            # Verifica se existe alguma matriz carregada.
            if estado["matriz"] is None:

                # A tarefa 5 necessita dos dados carregados
                # pela tarefa 1.
                print("É necessário carregar primeiro um ficheiro.")

            else:

                # Calcula as estatísticas utilizando a matriz guardada.
                # A função devolve um dicionário com os resultados.
                resultado = calcular_estatisticas(estado["matriz"])

                # Guarda as percentagens dos cinco níveis de risco.
                percentagens = resultado["percentagens"]

                # Apresenta o título da tarefa.
                print("\n===== Estatísticas =====")

                # Apresenta a percentagem de cada nível de risco.
                print(f"L (Baixo): {percentagens['L']:.2f}%")
                print(f"M (Moderado): {percentagens['M']:.2f}%")
                print(f"H (Elevado): {percentagens['H']:.2f}%")
                print(f"V (Muito elevado): {percentagens['V']:.2f}%")
                print(f"X (Máximo): {percentagens['X']:.2f}%")

                # Verifica se existem células combustíveis.
                if resultado["media"] is None:

                    # Não é possível calcular média ou máximo
                    # quando não existem células combustíveis.
                    print("Média das células combustíveis: N/A")
                    print("Valor máximo: N/A")

                else:

                    # Apresenta a média com duas casas decimais.
                    print(
                        f"Média das células combustíveis: "
                        f"{resultado['media']:.2f}"
                    )

                    # Apresenta o valor máximo e a respetiva posição.
                    print(
                        f"Valor máximo: {resultado['maximo']} "
                        f"na posição {resultado['posicao_maximo']}"
                    )

        # Qualquer opção que não esteja implementada é inválida.
        else:
            print("Opção inválida. Escolha 0, 1, 2 ou 5.")
