"""Geração do relatório em ficheiro (tarefa 13)."""

from funcoes.matriz import texto_cel, criar_mapa_risco, classificar_valor
from funcoes.estatisticas import calcular_estatisticas

def escrever_relatorio(nome_ficheiro, regiao, data, hora, matriz, estatisticas):
    """Escreve cabeçalho, matriz, mapa de símbolos e estatísticas."""
    # PLANO:
    # reutilizar a funçao, mapa simbolo e alterar os simbolos para novos simbolos.
    # abrir um ficheiro em modo escrita, o nome dele é o parametro nome_ficheiro
    # escrever nesse ficheiro:
    # Report written to 'example_report.txt'
    # File contents:
    # Report - parametro_regiao - parametro_data - parametro_hora
    # (2 line break)
    # Matrix:
    # matriz_do_victor
    # (2 line break)
    # Symbol map (. L, : M, + H, * V, # H, ~ non-combustile):
    # symbol_map (variavel)
    # (2line break)
    # Statistics:
    # a informaçao da funçao criada pela dircelene

    mapaDeRisco = criar_mapa_risco(matriz) #criar mapa com os simbolos usando a minha funçao

    #converter os simbolos antigos para os novos simbolos usando if statement e um loop para percorrer a matriz simbolos:

    matrizNovaSimbologia = []

    for linha in mapaDeRisco: #percorrer linhas do mapa de risco 

        linha_Simbologia_Nova = [] #linha com os novos simbolos

        for valor in linha: #percorrer o valor de cada linha e converter os valores
            if valor == "L":
                novo_simbolo = "."
            elif valor == "M":
                novo_simbolo = ":"
            elif valor == "H":
                novo_simbolo = "+"
            elif valor == "V":
                novo_simbolo = "*"
            elif valor == "H":
                novo_simbolo = "#"
            elif valor == -1:
                novo_simbolo = "~"

            linha_Simbologia_Nova.append(novo_simbolo) # adicionar o novo simbolo à linha

        matrizNovaSimbologia.append(" ".join(linha_Simbologia_Nova)) # junta todos os valores da lista com um espaço e torna a lista numa string

    matrizNovaSimbologiaLayout = "\n".join(matrizNovaSimbologia) # juntar as linhas duma matriz (lista de listas) com um linebreak, essa lista agora torna-se numa string tambem

    # Criar a funçao do victor denovo so que modificada (esta funçao vai mostrar a matriz aonde os valroes -1 sao "--"):

    matriz_victor_modified = []

    for linha in matriz:
        nova_linha = []

        for valor in linha:
            valorModificado = texto_cel(valor)
            nova_linha.append(valorModificado)

        matriz_victor_modified.append(" ".join(nova_linha))

    matrizVictorLayoutFinal = "\n".join(matriz_victor_modified)

    nome_do_ficheiro = nome_ficheiro # o nome do ficheiro tem de ser uma string obrigatoriamente entao nem leva str

    informacao_user_regiao = str(regiao) # informacao regiao, armazenado nessa variavel como tipo string

    informacao_user_data = str(data) # informacao data, tipo string

    informacao_user_hora = str(hora) # informacao hora, tipo string

    informacao_user_estatisticas = dict(estatisticas) # informacao de estatistica, o return da funçao da dircelene é um dicionario logo essa variavel assume o tipo dict

    # O layout da informacao da funçao estatistica tem de estar assim:
    # L (Low): 30.00% 
    # M (Moderate): 20.00% 
    # H (High): 10.00% 
    # V (Very high): 25.00% 
    # X (Maximum): 15.00% 
    # Average of combustible cells: 44.20 
    # Maximum value: 90 at (1, 5) 
    #como no lugar da estatisticas vai estar o return da funçao estatistica, sendo o return um dicionario
    #vamos ter que percorrer as "keys" desse dicionario e pegar no valor, armazena-lo dentro duma variavel
    #e no final adicionar os varios valores de cada key dentro de uma lista

    listaDeValoresEstatisticos = []

    for key in informacao_user_estatisticas:
        valorEstatistico = informacao_user_estatisticas[key]
        listaDeValoresEstatisticos.append(valorEstatistico)

    # obtenho: percentagens, media, valor maximo e posicao maximo
    #listaDeVal...[0] -> percentagens dos varios niveis, preciso de pegar no valor de cada nivel
    #listaDeVal...[1] -> media
    #listaDeVal...[2] -> valor maximo
    #listaDeVal...[3] -> posicao maximo
    #Isso acontece pq o return da funçao da dircelene devolve uma biblioteca aonde essa é a ordem definida dos valores:
    #primeiro percentagens, depois media, em seguida valor maximo e no fim posicao maximo.

    media = listaDeValoresEstatisticos[1]
    valor_maximo = listaDeValoresEstatisticos[2]
    posicao_maixmo = listaDeValoresEstatisticos[3]

    #o valor que se situa em listaDeVal...[0] vai ser do tipo dicionario, aonde as keys sao os niveis e os value sao as percentagens para cada key
    #para obtermos as percentagens vamos ter que mais uma vez desmontar o dicionario

    percentagensDicionario = listaDeValoresEstatisticos[0]

    listaDePercentagens = []

    for chave in percentagensDicionario:
        percentagem = percentagensDicionario[chave]
        listaDePercentagens.append(percentagem)

    #A lista de percentagem esta com esta com ordem crescente, ou seja, começa da percentagem de menor nivel ate maior
    #isto acontece porque a ordem da chave(nivel)/valor(percentagem) foi definido pela dircelene
    #com isso temos:
    #listaDePercentagens[0] -> L %
    #                   [1] -> M %
    #                   [2] -> H %
    #                   [3] -> V %
    #                   [4] -> X %

    percLow = listaDePercentagens[0]
    percMed = listaDePercentagens[1]
    percHigh = listaDePercentagens[2]
    percVeryHigh = listaDePercentagens[3]
    percExtreme = listaDePercentagens[4]

    # agora é so criar o ficheiro escrevendo a informaçao dada nos parametros + as variaveis que contem outras informaçoes

    with open(nome_do_ficheiro, "w") as file:
        file.write(f"Report written to {nome_do_ficheiro}\nFile contents:\nReport - {informacao_user_regiao} - {informacao_user_data} {informacao_user_hora}\n\nMatrix:\n{matrizVictorLayoutFinal}\n\nSymbol map (. L, : M, + H, * V, # H, ~ non-combustile):\n{matrizNovaSimbologiaLayout}\n\nStatistics:\nL (Low): {percLow:.2f}%\nM (Moderate): {percMed:.2f}%\nH (High): {percHigh:.2f}%\nV (Very high): {percVeryHigh:.2f}%\nX (Maximum): {percExtreme:.2f}%\nAverage of combustible cells: {media:.2f}\nMaximum value: {valor_maximo} at {posicao_maixmo}")

    return file