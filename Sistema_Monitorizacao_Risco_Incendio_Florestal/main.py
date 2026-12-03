"""Ponto de entrada do Sistema de Monitorização do Risco de Incêndios."""

from funcoes.menu import executar_menu


def main():
    # O estado é mantido aqui e passado às funções, sem variáveis globais.
    estado = {
        "matriz": None,
        "regiao": None,
        "data": None,
        "hora": None,
    }
    executar_menu(estado)


if __name__ == "__main__":
    main()
