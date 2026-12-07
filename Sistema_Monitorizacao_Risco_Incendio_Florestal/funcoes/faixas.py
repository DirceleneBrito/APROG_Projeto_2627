
def firebreak_candidates(matriz):
    # Crio duas listas onde uma vai guardar os índices das linhas que têm pelo menos 50% de células não combustíveis e outra para guardar os índices das colunas que cumprem a mesma condição.
    linhas_candidatas = []
    colunas_candidatas = []

    # Começamos por analisar as linhas da matriz e eu vou usar len(matriz) para saber quantas linhas existem na matriz.
    contador = 0
    for i in range(len(matriz)):
        # Percorremos todos os elementos da linha atual.
        for numero in matriz[i]:
            
 # Verificamos se o elemento tem o valor -1 (célula combustível). e aumentamos +1 no contador para saber quantas células não combustíveis existem na linha.
            if numero == -1:
                contador = contador + 1

# Calculamos a percentagem de células não combustíveis da linha
        percentagem = contador / len(matriz[i]) * 100
        # Verificamos se a percentagem é igual ou superior a 50%  e se cumprir a condição usamos a linha e guardamos o seu índice na lista linhas_candidatas.
        if percentagem >= 50:
            linhas_candidatas.append(i)
    #Colunas
    # uso len para  saber quantas colunas existem, utilizando a primeira coluna da matriz como referência (j)- coluna
    # E uso o contador para começarmos a contagem das colunas não combustíveis 
    contador = 0
    for j in range(len(matriz[0])):
        # Percorremos todas as linhas da matriz para analisar os elementos que pertencem à coluna atual.
        for i in range(len(matriz)):

# matriz[i][j] permite aceder à célula situada e verificamos se essa célula tem o valor -1 se encontrarmos uma célula não combustível, aumentamos o contador em uma unidade.
            if matriz[i][j] == -1:
             percentagem = contador / len(matriz) * 100

        # Verificamos se a coluna tem pelo menos 50% de células não combustíveis.
        if percentagem >= 50:
            colunas_candidatas.append(j)
    # verificamos se as duas listas continuam vazias.
    if len(linhas_candidatas) == 0 and len(colunas_candidatas) == 0:
# Se assim o for:
        print("There are no natural firebreaks.")

    else:
# Se encontrámos pelo menos uma linha ou coluna não combustíveis, apresentamos o título dos resultados.
        print("Natural firebreak candidates:")

        # Percorremos a lista de linhas e apresentamos o índice de cada linha encontrada.
        for i in linhas_candidatas:
            print("Row", i)

        # Percorremos a lista de colunas candidatas
        # e apresentamos o índice de cada coluna encontrada.
        for j in colunas_candidatas:
            print("Column", j)
