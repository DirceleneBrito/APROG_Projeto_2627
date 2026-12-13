
"""
Menu principal e ligação entre as tarefas do
Sistema de Monitorização do Risco de Incêndios Florestais.
"""

from pathlib import Path

# Tarefa 1: carregar os dados de um ficheiro.
from funcoes.ficheiros import Load

# Tarefa 10: analisar a evolução ao longo de vários dias.
from funcoes.ficheiros import evolucao_varios_dias

# Tarefas 2, 3 e 4: operações sobre a matriz.
from funcoes.matriz import (
    mostrar_matriz,
    criar_mapa_risco,
    ajustar_matriz,
    classificar_valor
)

# Tarefa 5: calcular estatísticas.
from funcoes.estatisticas import calcular_estatisticas

# Tarefa 6: identificar candidatas a faixas de contenção.
# Tarefa 14: distribuir as equipas de combate.
from funcoes.faixas import firebreak_candidates, equipas_combate

# Tarefas 7 e 12: análises espaciais e agrupamentos.
from funcoes.analise import torre_vigilancia, encontrar_grupos

# Tarefas 8, 9 e 16: propagação e simulação do incêndio.
from funcoes.incendio import (
    propagar_um_passo,
    simular_incendio,
    testar_faixa
)

# Tarefa 13: gerar relatório num ficheiro.
from funcoes.relatorio import escrever_relatorio

# Tarefa 11: percurso de evacuação mais curto.
# Tarefa 15: percurso de travessia mais seguro.
from funcoes.percursos import (
    encontrar_rota_evacuacao,
    caminho_mais_seguro
)

def mostrar_menu():
    """Apresenta todas as opções do programa."""

    print("\n===== Monitorização do Risco de Incêndios Florestais =====")

    print("0  - Sair")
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


def executar_menu(estado):
    """
    Executa o menu principal.

    O dicionário estado guarda e partilha os dados
    carregados e a matriz atualizada entre as tarefas.
    """

    opcao = -1

    # Inicializa a lista de células que estão a arder.
    # Esta lista será utilizada na tarefa 8.
    estado.setdefault("a_arder", [])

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

            # Pedir ao utilizador o nome do ficheiro.
            nome_ficheiro = input(
                "\nIntroduza o nome do ficheiro: "
            ).strip()

            # Verificar se o utilizador introduziu um nome.
            if not nome_ficheiro:
                print("Erro: nenhum ficheiro indicado. Nada foi carregado.")

            else:

                # Localizar o ficheiro na pasta dados.
                ficheiro = pasta_projeto / "dados" / nome_ficheiro

                # Verificar se o ficheiro existe.
                if ficheiro.is_file():

                    # Tentar carregar e validar o ficheiro.
                    resultado = Load(str(ficheiro))

                    # Só atualizar o estado se o ficheiro for válido.
                    if resultado is not None:

                        # Guardar os dados do ficheiro carregado.
                        estado["regiao"] = resultado[0]
                        estado["data"] = resultado[1]
                        estado["hora"] = resultado[2]
                        estado["matriz"] = resultado[3]

                        # Reiniciar o estado do incêndio. # Limpar os dados do incêndio da matriz anterior.
                        estado["a_arder"] = []

                else:
                    # Informar que o ficheiro não foi encontrado.
                    print(
                        "Erro: ficheiro não encontrado. Nada foi carregado."
                    )



        # OPÇÃO 2 - Tarefa 2: Mostrar matriz.
        elif opcao == 2:

            if estado["matriz"] is None:
                print("É necessário carregar primeiro um ficheiro.")
                continue

            print("\n===== Matriz carregada =====")
            mostrar_matriz(estado["matriz"])

        # OPÇÃO 3 - Tarefa 3: Mapa de risco.
        elif opcao == 3:

            # Verificar se já foi carregada uma matriz.
            if estado["matriz"] is None:
                print("É necessário carregar primeiro um ficheiro.")
                continue

            print("\n===== Mapa de risco =====")

            # Criar a matriz com os símbolos dos níveis de risco.
            mapa = criar_mapa_risco(estado["matriz"])

            # Percorrer todas as linhas do mapa.
            for linha in mapa:

                # Juntar os símbolos da linha, separando-os por espaços.
                print(" ".join(linha))

        # OPÇÃO 4 - Tarefa 4: Ajuste meteorológico.
        elif opcao == 4:

            if estado["matriz"] is None:
                print("É necessário carregar primeiro um ficheiro.")
                continue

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

            # Criar o mapa com os novos valores da matriz.
            mapa = criar_mapa_risco(estado["matriz"])

            # Percorrer e apresentar cada linha do mapa.
            for linha in mapa:
                print(" ".join(linha))

        # OPÇÃO 5 - Tarefa 5: Estatísticas.
        elif opcao == 5:

            if estado["matriz"] is None:
                print("É necessário carregar primeiro um ficheiro.")
                continue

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

        # OPÇÃO 6 - Tarefa 6: Candidatas a faixa de contenção.
        elif opcao == 6:

            if estado["matriz"] is None:
                print("É necessário carregar primeiro um ficheiro.")
                continue

            print("\n===== Candidatas a faixas de contenção =====")

            # Analisar as linhas e colunas da matriz.
            firebreak_candidates(estado["matriz"])

        # OPÇÃO 7 - Tarefa 7: Localização de torre de vigilância.
        elif opcao == 7:

            if estado["matriz"] is None:
                print("É necessário carregar primeiro um ficheiro.")
                continue

            print("\n===== Localização da torre de vigilância =====")

            # Solicitar K e procurar a melhor localização para a torre.
            torre_vigilancia(estado["matriz"])

        # OPÇÃO 8 - Tarefa 8: Propagação do incêndio (1 passo).
        elif opcao == 8:

            # Verificar se já foi carregada uma matriz.
            if estado["matriz"] is None:
                print("É necessário carregar primeiro um ficheiro.")
                continue

            print("\n===== Propagação do incêndio =====")

            # Preparar uma lista temporária para a primeira ignição.
            ignicao_inicial = []

            # Verificar se ainda não existe uma célula em combustão.
            if len(estado["a_arder"]) == 0:

                try:
                    # Solicitar a linha da célula de ignição.
                    linha = int(input("Introduza a linha da ignição: "))

                    # Solicitar a coluna da célula de ignição.
                    coluna = int(input("Introduza a coluna da ignição: "))

                except ValueError:
                    print("Posição inválida. Introduza números inteiros.")
                    continue

                # Obter a matriz atualmente carregada.
                matriz = estado["matriz"]

                # Verificar se a linha está dentro dos limites da matriz.
                if not (0 <= linha < len(matriz)):
                    print("Erro: linha fora dos limites da matriz.")
                    continue

                # Verificar se a coluna está dentro dos limites da matriz.
                if not (0 <= coluna < len(matriz[linha])):
                    print("Erro: coluna fora dos limites da matriz.")
                    continue

                # Verificar se a célula escolhida pode iniciar um incêndio.
                nivel = classificar_valor(matriz[linha][coluna])

                if nivel in (".", "L"):
                    print("Erro: escolha uma célula com nível M, H, V ou X.")
                    continue

                # Guardar a posição inicial do incêndio.
                ignicao_inicial = [(linha, coluna)]

            # Solicitar a direção do vento.
            vento = input(
                "Introduza a direção do vento (N, S, E ou W): "
            )

            try:
                # Se for a primeira ignição, utilizar a posição introduzida.
                if len(estado["a_arder"]) == 0:
                    incendio_atual = ignicao_inicial
                else:
                    incendio_atual = estado["a_arder"]

                # Executar um passo de propagação do incêndio.
                novo_estado = propagar_um_passo(
                    estado["matriz"],
                    incendio_atual,
                    vento
                )

                # Atualizar o estado apenas se a propagação for bem-sucedida.
                estado["a_arder"] = novo_estado

                # Criar a matriz com os símbolos dos níveis de risco.
                mapa = criar_mapa_risco(estado["matriz"])

                print(f"\nEstado após 1 passo (ignição ({linha}, {coluna}), vento de {vento}):")

                # Percorrer todas as linhas do mapa.
                for i in range(len(mapa)):

                    # Criar uma lista para guardar os símbolos da linha.
                    linha_mapa = []

                    # Percorrer todas as colunas.
                    for j in range(len(mapa[i])):

                        # Verificar se a célula está em combustão.
                        if (i, j) in estado["a_arder"]:
                            linha_mapa.append("*")
                        else:
                            linha_mapa.append(mapa[i][j])

                    # Apresentar a linha completa do mapa.
                    print(" ".join(linha_mapa))

            except ValueError as erro:

                # Apresentar uma mensagem se a direção do vento for inválida.
                print("Erro:", erro)


        
        # OPÇÃO 9 - Tarefa 9: Simulação completa do incêndio.
        elif opcao == 9:

            # Verificar se já foi carregada uma matriz.
            if estado["matriz"] is None:
                print("É necessário carregar primeiro um ficheiro.")
                continue

            print("\n===== Simulação completa do incêndio =====")

            try:
                # Solicitar a linha da célula de ignição.
                linha = int(
                    input("Introduza a linha da ignição: ")
                )

                # Solicitar a coluna da célula de ignição.
                coluna = int(
                    input("Introduza a coluna da ignição: ")
                )

                # Guardar as coordenadas da ignição.
                ignicao = (linha, coluna)

                # Solicitar a direção do vento.
                vento = input(
                    "Introduza a direção do vento (N, S, E ou W): "
                )

                # Executar a simulação completa.
                resultado = simular_incendio(
                    estado["matriz"],
                    ignicao,
                    vento
                )

                # Apresentar o resultado da simulação.
                print("\n" + resultado)

            except ValueError as erro:

                # Apresentar uma mensagem caso exista algum erro.
                print("\nErro:", erro)


        # OPÇÃO 10 - Tarefa 10: Evolução ao longo de vários dias.
        # Esta tarefa não necessita de uma matriz previamente carregada.
        elif opcao == 10:

            # Solicitar o caminho da pasta que contém os ficheiros.
            caminho = input(
                "\nIntroduza o caminho da pasta das medições: "
            )

            # Executar a análise da evolução das medições.
            evolucao_varios_dias(caminho)

        
        # OPÇÃO 11 - Tarefa 11: Percurso de evacuação mais curto.
        elif opcao == 11:

            # Verificar se já foi carregada uma matriz.
            if estado["matriz"] is None:
                print("É necessário carregar primeiro um ficheiro.")
                continue

            print("\n===== Percurso de evacuação mais curto =====")

            try:
                # Solicitar a linha da aldeia.
                linha = int(
                    input("Introduza a linha da aldeia: ")
                )

                # Solicitar a coluna da aldeia.
                coluna = int(
                    input("Introduza a coluna da aldeia: ")
                )

                # Guardar a posição da aldeia num tuplo.
                aldeia = (linha, coluna)

                # Procurar o percurso de evacuação.
                resultado = encontrar_rota_evacuacao(
                    estado["matriz"],
                    aldeia
                )

                # Verificar se foi encontrado um percurso.
                if resultado is None:

                    print(
                        "\nNão existe um percurso de evacuação possível."
                    )

                else:
                    # Separar a rota do número de passos.
                    rota, passos = resultado

                    print("\nPercurso de evacuação encontrado:")

                    # Apresentar as coordenadas da rota.
                    print(
                        "Rota: " +
                        " -> ".join(
                            f"({linha}, {coluna})"
                            for linha, coluna in rota
                        )
                    )

                    # Apresentar o número de passos necessários.
                    print(f"Número de passos: {passos}")

            except ValueError:
                # Tratar entradas que não sejam números inteiros.
                print(
                    "\nErro: introduza coordenadas com números inteiros."
                )


        # OPÇÃO 12 - Tarefa 12: Grupos de combustível.
        elif opcao == 12:

            # Verificar se já foi carregada uma matriz.
            if estado["matriz"] is None:
                print("É necessário carregar primeiro um ficheiro.")
                continue

            print("\n===== Grupos de combustível =====")

            # Solicitar ao utilizador o nível limite.
            nivel_limite = input(
                "Introduza o nível limite (L, M, H, V ou X): "
            ).strip().upper()

            # Verificar se o nível introduzido é válido.
            if nivel_limite not in ["L", "M", "H", "V", "X"]:
                print("Nível inválido. Escolha L, M, H, V ou X.")
                continue

            # Encontrar os grupos de combustível.
            resultado = encontrar_grupos(
                estado["matriz"],
                nivel_limite
            )

            # Apresentar o número de grupos encontrados.
            print("\nNúmero de grupos:", resultado["numero_grupos"])

            # Apresentar os tamanhos por ordem decrescente.
            print("Tamanhos dos grupos:", resultado["tamanhos"])

            # Verificar se foi encontrado pelo menos um grupo.
            if resultado["numero_grupos"] > 0:

                # Apresentar o tamanho do maior grupo.
                print("Tamanho do maior grupo:", resultado["maior_tamanho"])

                # Obter a primeira célula do maior grupo.
                primeira_celula = resultado["primeira_celula_maior"]

                # Apresentar a posição da primeira célula.
                print("Primeira célula do maior grupo:", primeira_celula)

            else:
                print("Não foram encontrados grupos para este nível.")

        
        # OPÇÃO 13 - Tarefa 13: Gerar ficheiro de relatório.
        elif opcao == 13:

            # Verificar se já foi carregada uma matriz.
            if estado["matriz"] is None:
                print("É necessário carregar primeiro um ficheiro.")
                continue

            print("\n===== Geração do relatório =====")

            # Solicitar o nome do ficheiro onde será guardado o relatório.
            nome_ficheiro = input(
                "Introduza o nome do ficheiro do relatório: "
            ).strip()

            # Verificar se o utilizador introduziu um nome.
            if not nome_ficheiro:
                print("Erro: nome do ficheiro não indicado.")
                continue

            # Obter a pasta principal do projeto.
            pasta_projeto = Path(__file__).resolve().parents[1]

            # Definir o caminho completo do relatório.
            caminho_relatorio = pasta_projeto / nome_ficheiro

            try:
                # Calcular as estatísticas da matriz atual.
                estatisticas = calcular_estatisticas(
                    estado["matriz"]
                )

                # Gerar e guardar o relatório no ficheiro indicado.
                escrever_relatorio(
                    str(caminho_relatorio),
                    estado["regiao"],
                    estado["data"],
                    estado["hora"],
                    estado["matriz"],
                    estatisticas
                )

            except (OSError, ValueError) as erro:

                # Apresentar uma mensagem caso ocorra algum erro.
                print("\nErro ao criar o relatório:", erro)


        # OPÇÃO 14 - Tarefa 14: Equipas de combate.
        elif opcao == 14:

            # Verificar se já foi carregada uma matriz.
            if estado["matriz"] is None:
                print("É necessário carregar primeiro um ficheiro.")
                continue

            print("\n===== Equipas de combate =====")

            # Executar a função da tarefa 14.
            equipas_combate(estado["matriz"])

        
        # OPÇÃO 15 - Tarefa 15: Percurso de travessia mais seguro.
        elif opcao == 15:

            # Verificar se já foi carregada uma matriz.
            if estado["matriz"] is None:
                print("É necessário carregar primeiro um ficheiro.")
                continue

            print("\n===== Percurso de travessia mais seguro =====")

            # Executar a função que procura o percurso com menor risco.
            caminho_mais_seguro(estado["matriz"])


       
        # OPÇÃO 16 - Tarefa 16: Teste de faixa de contenção.
        elif opcao == 16:

            # Verificar se já foi carregada uma matriz.
            if estado["matriz"] is None:
                print("É necessário carregar primeiro um ficheiro.")
                continue

            print("\n===== Teste de faixa de contenção =====")

            try:
                # Solicitar a linha ou coluna que será convertida.
                entrada_faixa = input(
                    "Introduza a faixa (R número ou C número): "
                ).strip().upper()

                # Separar o tipo de faixa e o respetivo índice.
                partes = entrada_faixa.split()

                if len(partes) != 2:
                    raise ValueError(
                        "Formato inválido. Utilize, por exemplo, R 3 ou C 2."
                    )

                tipo_faixa = partes[0]
                indice_faixa = int(partes[1])

                # Guardar a faixa num tuplo.
                faixa = (tipo_faixa, indice_faixa)

                # Solicitar a posição da célula de ignição.
                linha_ignicao = int(
                    input("Introduza a linha da ignição: ")
                )

                coluna_ignicao = int(
                    input("Introduza a coluna da ignição: ")
                )

                ignicao = (linha_ignicao, coluna_ignicao)

                # Solicitar a posição da aldeia.
                linha_aldeia = int(
                    input("Introduza a linha da aldeia: ")
                )

                coluna_aldeia = int(
                    input("Introduza a coluna da aldeia: ")
                )

                aldeia = (linha_aldeia, coluna_aldeia)

                # Solicitar a direção do vento.
                vento = input(
                    "Introduza a direção do vento (N, S, E ou W): "
                ).strip().upper()

                # Executar o teste da faixa de contenção.
                resultado = testar_faixa(
                    estado["matriz"],
                    faixa,
                    ignicao,
                    aldeia,
                    vento
                )

                # Verificar o resultado sem faixa de contenção.
                if resultado["aldeia_arde_sem"]:
                    print("\nSem faixa de contenção: a aldeia arde.")
                else:
                    print("\nSem faixa de contenção: a aldeia não arde.")

                # Verificar o resultado com faixa de contenção.
                if resultado["aldeia_arde_com"]:
                    print("Com faixa de contenção: a aldeia arde.")
                else:
                    print("Com faixa de contenção: a aldeia não arde.")

                # Apresentar a conclusão final.
                print(resultado["conclusao"])

            except ValueError as erro:

                # Apresentar erros de entrada ou de validação.
                print("\nErro:", erro)


        # Qualquer outra opção é inválida.
        else:

            print(
                "Opção inválida. Escolha um número entre 0 e 16."
            )
