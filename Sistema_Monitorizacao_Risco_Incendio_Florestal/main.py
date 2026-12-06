
"""
Ponto de entrada do Sistema de Monitorização
do Risco de Incêndio Florestal.
"""

from funcoes.menu import executar_menu


def main():
    # Dicionário que guarda o estado atual do sistema.
    # Os dados são partilhados com as funções através deste dicionário,
    # evitando a utilização de variáveis globais.
    estado = {
        "matriz": None,
        "regiao": None,
        "data": None,
        "hora": None
    }

    # Inicia o menu principal do programa.
    executar_menu(estado)


# Executa a função main apenas quando este ficheiro é executado diretamente.
if __name__ == "__main__":
    main()
