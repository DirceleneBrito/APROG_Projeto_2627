"""Geração do relatório em ficheiro (tarefa 13)."""

from funcoes.matriz import texto_cel, criar_mapa_risco


def escrever_relatorio(nome_ficheiro, regiao, data, hora, matriz, estatisticas):
    """Escreve cabeçalho, matriz, mapa de símbolos e estatísticas."""

    # PLANO:
    # reutilizar a função do mapa de símbolos e alterar os símbolos para novos símbolos.
    # abrir um ficheiro em modo escrita, o nome dele é o parâmetro nome_ficheiro
    # escrever nesse ficheiro:
    # Relatório escrito em 'example_report.txt'
    # Conteúdo do ficheiro:
    # Relatório - parâmetro_regiao - parâmetro_data - parâmetro_hora
    # (2 mudanças de linha)
    # Matriz:
    # matriz_do_victor
    # (2 mudanças de linha)
    # Mapa de símbolos (. L, : M, + H, * V, # X, ~ não combustível):
    # mapa_de_simbolos (variável)
    # (2 mudanças de linha)
    # Estatísticas:
    # a informação da função criada pela Dircelene

    mapaDeRisco = criar_mapa_risco(matriz)  # criar mapa com os símbolos usando a minha função

    # converter os símbolos antigos para os novos símbolos usando if e um ciclo
    # para percorrer a matriz de símbolos:

    matrizNovaSimbologia = []

    for linha in mapaDeRisco:  # percorrer linhas do mapa de risco

        linha_Simbologia_Nova = []  # linha com os novos símbolos

        for valor in linha:  # percorrer o valor de cada linha e converter os valores
            if valor == "L":
                novo_simbolo = "."
            elif valor == "M":
                novo_simbolo = ":"
            elif valor == "H":
                novo_simbolo = "+"
            elif valor == "V":
                novo_simbolo = "*"
            elif valor == "X":
                novo_simbolo = "#"
            elif valor == ".":
                novo_simbolo = "~"

            linha_Simbologia_Nova.append(novo_simbolo)  # adicionar o novo símbolo à linha

        matrizNovaSimbologia.append(" ".join(linha_Simbologia_Nova))  # juntar todos os valores da lista com um espaço e transformar a lista numa string

    matrizNovaSimbologiaLayout = "\n".join(matrizNovaSimbologia)  # juntar as linhas de uma matriz (lista de listas) com uma mudança de linha

    # Criar a função do Victor novamente, mas modificada (eu estou a criar esta funçao denovo pq a funçao do vitor nao tem return aonde posso armazenar a matriz dentro de uma variavel. A funcao dele tem um print que apenas representa a funçao na consola. E tambem a funcao dele cria uma matriz sem estar no formato: listas dentro de uma lista)
    # (esta função vai mostrar a matriz onde os valores -1 são "--"):

    matriz_victor_modified = []

    for linha in matriz:
        nova_linha = []

        for valor in linha:
            valorModificado = texto_cel(valor)
            nova_linha.append(f"{valorModificado:>2}") #"f{valorModificado:>2}" adiciona o valor à nova linha da matriz, transformando-o numa string e alinhando-o à direita com uma largura mínima de 2 caracteres

        matriz_victor_modified.append(" ".join(nova_linha))

    matrizVictorLayoutFinal = "\n".join(matriz_victor_modified)

    nome_do_ficheiro = nome_ficheiro  # o nome do ficheiro tem de ser uma string obrigatoriamente

    informacao_user_regiao = str(regiao)  # informação da região, armazenada nessa variável como tipo string

    informacao_user_data = str(data)  # informação da data, tipo string

    informacao_user_hora = str(hora)  # informação da hora, tipo string

    informacao_user_estatisticas = dict(estatisticas)  # informação estatística, o retorno da função da Dircelene é um dicionário

    # O formato da informação da função estatística tem de estar assim:
    # L (Baixo): 30.00%
    # M (Moderado): 20.00%
    # H (Elevado): 10.00%
    # V (Muito elevado): 25.00%
    # X (Máximo): 15.00%
    # Média das células combustíveis: 44.20
    # Valor máximo: 90 em (1, 5)
    # Como no lugar das estatísticas vai estar o retorno da função estatística,
    # sendo o retorno um dicionário, vamos percorrer as chaves desse dicionário
    # e obter os valores, armazenando-os dentro de uma lista.

    listaDeValoresEstatisticos = []

    for key in informacao_user_estatisticas:
        valorEstatistico = informacao_user_estatisticas[key]
        listaDeValoresEstatisticos.append(valorEstatistico)

    # obtenho: percentagens, média, valor máximo e posição do máximo
    # listaDeValoresEstatisticos[0] -> percentagens dos vários níveis
    # listaDeValoresEstatisticos[1] -> média
    # listaDeValoresEstatisticos[2] -> valor máximo
    # listaDeValoresEstatisticos[3] -> posição do máximo
    # Isto acontece porque o retorno da função da Dircelene devolve um dicionário
    # onde esta é a ordem definida dos valores:
    # primeiro percentagens, depois média, em seguida valor máximo e no fim posição do máximo.

    media = listaDeValoresEstatisticos[1]
    valor_maximo = listaDeValoresEstatisticos[2]
    posicao_maixmo = listaDeValoresEstatisticos[3]

    # O valor que se situa em listaDeValoresEstatisticos[0] vai ser do tipo dicionário,
    # onde as chaves são os níveis e os valores são as percentagens para cada nível.
    # Para obtermos as percentagens vamos ter que, mais uma vez, percorrer o dicionário.

    percentagensDicionario = listaDeValoresEstatisticos[0]

    listaDePercentagens = []

    for chave in percentagensDicionario:
        percentagem = percentagensDicionario[chave]
        listaDePercentagens.append(percentagem)

    # A lista de percentagens está por ordem crescente dos níveis,
    # ou seja, começa da percentagem do nível mais baixo até ao mais elevado.
    # Isto acontece porque a ordem das chaves (nível) e dos valores (percentagem)
    # foi definida pela Dircelene.
    # Com isso temos:
    # listaDePercentagens[0] -> L %
    #                   [1] -> M %
    #                   [2] -> H %
    #                   [3] -> V %
    #                   [4] -> X %

    percLow = listaDePercentagens[0]
    percMed = listaDePercentagens[1]
    percHigh = listaDePercentagens[2]
    percVeryHigh = listaDePercentagens[3]
    percExtreme = listaDePercentagens[4]

    # agora é só criar o ficheiro escrevendo a informação dada nos parâmetros
    # mais as variáveis que contêm outras informações

    with open(nome_do_ficheiro, "w", encoding="utf-8") as file:

        file.write(
            f"Relatório - {informacao_user_regiao} - "
            f"{informacao_user_data} {informacao_user_hora}\n\n"

            f"Matriz:\n"
            f"{matrizVictorLayoutFinal}\n\n"

            f"Mapa de símbolos (. L, : M, + H, * V, # X, ~ não combustível):\n"
            f"{matrizNovaSimbologiaLayout}\n\n"

            f"Estatísticas:\n"
            f"L (Baixo): {percLow:.2f}%\n"
            f"M (Moderado): {percMed:.2f}%\n"
            f"H (Elevado): {percHigh:.2f}%\n"
            f"V (Muito elevado): {percVeryHigh:.2f}%\n"
            f"X (Máximo): {percExtreme:.2f}%\n"
            f"Média das células combustíveis: {media:.2f}\n"
            f"Valor máximo: {valor_maximo} em {posicao_maixmo}"
        )

    print(f"Relatório escrito em '{nome_do_ficheiro}'.")
    return nome_do_ficheiro
