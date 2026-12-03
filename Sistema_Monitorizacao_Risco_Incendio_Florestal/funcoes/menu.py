"""Menu principal e ligação entre as tarefas."""


def mostrar_menu():
    print("\\n===== Monitorização do Risco de Incêndios Florestais =====")
    print(" 1 - Carregar ficheiro")
    print(" 2 - Mostrar matriz")
    print(" 3 - Mapa de risco")
    print(" 4 - Ajuste meteorológico")
    print(" 5 - Estatísticas")
    print(" 6 - Candidatas a faixa de contenção")
    print(" 7 - Localização de torre de vigilância")
    print(" 8 - Propagação do incêndio (1 passo)")
    print(" 9 - Simulação completa")
    print("10 - Evolução ao longo de vários dias")
    print("11 - Percurso de evacuação mais curto (extra)")
    print("12 - Grupos de combustível (extra)")
    print("13 - Ficheiro de relatório (extra)")
    print("14 - Equipas de combate a incêndios (extra)")
    print("15 - Percurso de travessia mais seguro (extra)")
    print("16 - Teste de faixa de contenção (extra)")
    print(" 0 - Sair")


def executar_menu(estado):
    """Repete o menu até o utilizador escolher 0."""
    opcao = -1
    while opcao != 0:
        mostrar_menu()
        try:
            opcao = int(input("Opção: "))
        except ValueError:
            print("Opção inválida. Introduza um número.")
            continue

        if opcao == 0:
            print("Programa terminado.")
        elif estado["matriz"] is None and opcao not in (1,):
            print("É necessário carregar primeiro um ficheiro.")
        else:
            # TODO: encaminhar cada opção para a função correspondente.
            # Manter este menu simples: cálculos devem ficar nos outros módulos.
            print("Tarefa ainda não implementada.")
