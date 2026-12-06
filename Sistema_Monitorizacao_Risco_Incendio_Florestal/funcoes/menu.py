
"""
Menu principal e ligação entre as tarefas do
Sistema de Monitorização do Risco de Incêndios Florestais.
"""

from pathlib import Path

# Tarefa 1: carregar os dados de um ficheiro.
from funcoes.ficheiros import Load

# Tarefas 2, 3 e 4: operações sobre a matriz.
from funcoes.matriz import (
    mostrar_matriz,
    criar_mapa_risco,
    ajustar_matriz
)

# Tarefa 5: calcular estatísticas.
from funcoes.estatisticas import calcular_estatisticas


def mostrar_menu():
    """Apresenta todas as opções do programa."""

    print("\n===== Monitorização do Risco de Incêndios Florestais =====")

    print("1  - Carregar ficheiro")
    print("2  - Mostrar matriz")
    print("3  - Mapa de risco")
    print("4  - Ajuste meteorológico")
    print("5  - Estatísticas")
    print("6  - Candidatas a faixa de contenção")
    print("7  - Localização de torre de vigilância")
    print("8  - Propagação do incêndio (1 passo)")
    print("9  - Simulação completa")
    print("10 - Evolução ao longo de vários dias")
    print("11 - Percurso de evacuação mais curto (extra)")
    print("12 - Grupos de combustível (extra)")
    print("13 - Ficheiro de relatório (extra)")
    print("14 - Equipas de combate a incêndios (extra)")
    print("15 - Percurso de travessia mais seguro (extra)")
    print("16 - Teste de faixa de contenção (extra)")
    print("0  - Sair")


def executar_menu(estado):
    """
    Executa o menu principal.

    O dicionário estado guarda e partilha os dados
    carregados e a matriz atualizada entre as tarefas.
    """

    opcao = -1

    # O menu continua até o utilizador escolher 0.
    while opcao != 0:

        mostrar_menu()

        # Ler a opção escolhida pelo utilizador.
        try:
            opcao = int(input("\nEscolha uma opção: "))

        except ValueError:
            print("Opção inválida. Introduza um número.")
            continue

        # OPÇÃO 0 - Sair do programa.
        if opcao == 0:
            print("\nPrograma terminado.")

        # OPÇÃO 1 - Tarefa 1: Carregar ficheiro.
        elif opcao == 1:

            # Obter a pasta principal do projeto.
            pasta_projeto = Path(__file__).resolve().parents[1]

            # Localizar o ficheiro Valbom.txt.
            ficheiro = pasta_projeto / "dados" / "Valbom.txt"

            # Verificar se o ficheiro existe.
            if ficheiro.is_file():

                # Carregar os dados do ficheiro.
                resultado = Load(str(ficheiro))

                if resultado is not None:

                    # Guardar os dados no estado.
                    estado["regiao"] = resultado[0]
                    estado["data"] = resultado[1]
                    estado["hora"] = resultado[2]
                    estado["matriz"] = resultado[3]

                    print("\nFicheiro carregado com sucesso.")

            else:
                print("\nNão foi possível localizar Valbom.txt.")

        # Verificar se as tarefas seguintes necessitam
        # de uma matriz previamente carregada.
        elif opcao in range(2, 17):

            if estado["matriz"] is None:
                print("É necessário carregar primeiro um ficheiro.")
                continue

            # OPÇÃO 2 - Tarefa 2: Mostrar matriz.
            if opcao == 2:

                print("\n===== Matriz carregada =====")
                mostrar_matriz(estado["matriz"])

            # OPÇÃO 3 - Tarefa 3: Mapa de risco.
            elif opcao == 3:

                print("\n===== Mapa de risco =====")
                print(criar_mapa_risco(estado["matriz"]))

            # OPÇÃO 4 - Tarefa 4: Ajuste meteorológico.
            elif opcao == 4:

                try:
                    percentagem = float(
                        input("Introduza a percentagem de ajuste: ")
                    )

                except ValueError:
                    print("Percentagem inválida. Introduza um número.")
                    continue

                # Ajustar a matriz e guardar a nova versão.
                estado["matriz"] = ajustar_matriz(
                    estado["matriz"],
                    percentagem
                )

                print(f"\nAjuste de {percentagem}% aplicado.")

                # Apresentar a matriz atualizada.
                print("\nMatriz atualizada:")
                mostrar_matriz(estado["matriz"])

                # Apresentar o mapa de risco atualizado.
                print("\nMapa de risco atualizado:")
                print(criar_mapa_risco(estado["matriz"]))

            # OPÇÃO 5 - Tarefa 5: Estatísticas.
            elif opcao == 5:

                # Calcular estatísticas da matriz atual.
                resultado = calcular_estatisticas(estado["matriz"])

                percentagens = resultado["percentagens"]

                print("\n===== Estatísticas =====")

                print(f"L (Baixo): {percentagens['L']:.2f}%")
                print(f"M (Moderado): {percentagens['M']:.2f}%")
                print(f"H (Elevado): {percentagens['H']:.2f}%")
                print(f"V (Muito elevado): {percentagens['V']:.2f}%")
                print(f"X (Máximo): {percentagens['X']:.2f}%")

                # Verificar se existem células combustíveis.
                if resultado["media"] is None:

                    print("Média das células combustíveis: N/A")
                    print("Valor máximo: N/A")

                else:

                    print(
                        f"Média das células combustíveis: "
                        f"{resultado['media']:.2f}"
                    )

                    print(
                        f"Valor máximo: {resultado['maximo']} "
                        f"na posição {resultado['posicao_maximo']}"
                    )

            # OPÇÕES 6 A 16 - Aguardam integração das funções.
            else:

                print(
                    f"\nA tarefa {opcao} ainda não está "
                    "integrada no menu."
                )

        # Qualquer outra opção é inválida.
        else:
            print("Opção inválida. Escolha um número entre 0 e 16.")
