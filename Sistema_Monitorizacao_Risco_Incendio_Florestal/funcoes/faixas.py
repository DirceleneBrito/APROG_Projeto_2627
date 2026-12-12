
def firebreak_candidates(matriz):
    # Crio duas listas onde uma vai guardar os índices das linhas que têm pelo menos 50% de células não combustíveis e outra para guardar os índices das colunas que cumprem a mesma condição.
    linhas_candidatas = []
    colunas_candidatas = []

    # Começamos por analisar as linhas da matriz e eu vou usar len(matriz) para saber quantas linhas existem na matriz.
    
    for i in range(len(matriz)):
        contador = 0
        # Percorremos todos os elementos da linha atual.
        for numero in matriz[i]:
            
 # Verificamos se o elemento tem o valor -1 (célula não combustível). e aumentamos +1 no contador para saber quantas células não combustíveis existem na linha.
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
    for j in range(len(matriz[0])):
        contador = 0
        # Percorremos todas as linhas da matriz para analisar os elementos que pertencem à coluna atual.
        for i in range(len(matriz)):

# matriz[i][j] permite aceder à célula situada e verificamos se essa célula tem o valor -1 se encontrarmos uma célula não combustível, aumentamos o contador em uma unidade.
            if matriz[i][j] == -1:
                contador = contador + 1
        percentagem = contador / len(matriz) * 100

        # Verificamos se a coluna tem pelo menos 50% de células não combustíveis.
        if percentagem >= 50:
            colunas_candidatas.append(j)
    # verificamos se as duas listas continuam vazias.
    if len(linhas_candidatas) == 0 and len(colunas_candidatas) == 0:
# Se assim o for:
        print("Não existem aceiros naturais")

    else:
# Se encontrámos pelo menos uma linha ou coluna não combustíveis, apresentamos o título dos resultados.
        print("Candidatos a aceiros:")

        # Percorremos a lista de linhas e apresentamos o índice de cada linha encontrada.
        for i in linhas_candidatas:
            print("Linha", i)

        # Percorremos a lista de colunas candidatas
        # e apresentamos o índice de cada coluna encontrada.
        for j in colunas_candidatas:
            print("Coluna", j)

#Tarefa14
def equipas_combate(matriz):
    # Pergunto ao utilizador quantas equipas existem e converto o texto para número inteiro.
    n = int(input("Número de equipas: "))

    # Crio uma matriz vazia onde vou guardar a cópia da matriz original.
    copia = []

    # Percorro cada linha da matriz original.
    for linha in matriz:
        # Crio uma linha nova e vazia para guardar os valores copiados.
        nova_linha = []

        # Percorro todos os valores da linha atual.
        for valor in linha:
            # Copio o valor para a linha nova.
            nova_linha.append(valor)

        # Junto a linha copiada à matriz copia.
        copia.append(nova_linha)

