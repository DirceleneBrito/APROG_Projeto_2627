from pathlib import Path
from funcoes.matriz import mostrar_matriz, criar_mapa_risco

def firebreak_candidates(matriz):
    # Crio duas listas onde uma vai guardar os índices das linhas que têm pelo menos 50% de células não combustíveis e outra para guardar os índices das colunas que cumprem a mesma condição.
    linhas_candidatas = []
    colunas_candidatas = []

    # Começamos por analisar as linhas da matriz e eu vou usar len(matriz) para saber quantas linhas existem na matriz.
    for i in range(len(matriz)):
        contador = 0

        # Percorremos todos os elementos da linha atual.
        for numero in matriz[i]:
            # Verificamos se o elemento tem o valor -1 (célula combustível). e aumentamos +1 no contador para saber quantas células não combustíveis existem na linha.
            if numero == -1:
                contador = contador + 1
         # Evitar divisão por zero.
        if len(matriz[i]) > 0:
            # Calculamos a percentagem de células não combustíveis da linha
            percentagem = contador / len(matriz[i]) * 100

            # Verificamos se a percentagem é igual ou superior a 50%  e se cumprir a condição usamos a linha e guardamos o seu índice na lista linhas_candidatas.
            if percentagem >= 50:
                linhas_candidatas.append(i)

    #Colunas
    # uso len para  saber quantas colunas existem, utilizando a primeira coluna da matriz como referência (j)- coluna
    # E uso o contador para começarmos a contagem das colunas não combustíveis 
    if len(matriz) > 0:
        # Percorremos todas as colunas.
        for j in range(len(matriz[0])):
            # reiniciamos o contador para cada coluna.
            contador = 0

            # Percorremos todas as linhas da matriz para analisar os elementos que pertencem à coluna atual.
            for i in range(len(matriz)):
                # matriz[i][j] permite aceder à célula situada e verificamos se essa célula tem o valor -1 se encontrarmos uma célula não combustível, aumentamos o contador em uma unidade.
                if matriz[i][j] == -1:
                    contador = contador + 1

            # Calcular a percentagem de células não combustíveis.        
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
def vizinhos_perigosos(matriz, i, j):
    # Posições dos vizinhos com nível H, V ou X (valor >= 40), dentro da matriz.
    lista = []
    for a in range(i - 1, i + 2):
        for b in range(j - 1, j + 2):
            if 0 <= a < len(matriz) and 0 <= b < len(matriz[0]) and (a, b) != (i, j) and matriz[a][b] >= 40:
                lista.append((a, b))
    return lista


def equipas_combate(matriz):
    n = int(input("Número de equipas: "))

    # Cópia da matriz, para não alterar a original.
    copia = []
    for linha in matriz:
        copia.append(linha[:])

    for equipa in range(1, n + 1):
        # Procuro a célula combustível com mais vizinhos perigosos.
        # Só troco se for MAIOR: o empate fica com a mais a norte e a oeste.
        melhor_pos, melhor_viz = None, []
        for i in range(len(copia)):
            for j in range(len(copia[0])):
                viz = vizinhos_perigosos(copia, i, j)
                if copia[i][j] != -1 and len(viz) > len(melhor_viz):
                    melhor_pos, melhor_viz = (i, j), viz

        # Sem vizinhos perigosos em lado nenhum: não há mais nada a conter.
        if melhor_pos is None:
            print("Não é necessário mais contenção")
            break

        # Faixa de contenção: a célula escolhida e os vizinhos passam a -1.
        i, j = melhor_pos
        copia[i][j] = -1
        for a, b in melhor_viz:
            copia[a][b] = -1
        print(f"Equipa {equipa} em ({i}, {j}): {len(melhor_viz) + 1} células contidas")

    # Resultado final.
    print("\nMatriz final:")
    mostrar_matriz(copia)
    print("\nMapa de risco final:")
    for linha in criar_mapa_risco(copia):
        print(" ".join(linha))
