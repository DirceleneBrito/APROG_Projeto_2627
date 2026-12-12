# Importar a função que transforma os valores da matriz
# nos respetivos níveis de risco: L, M, H, V, X ou .
from funcoes.matriz import criar_mapa_risco

"""Análises espaciais e agrupamentos (tarefas 7 e 12)."""
#Tarefa 7
def pedir_k(matriz):
    """Esta função verifica se o valor k está correto"""
    try:
        k = int(input("Insira o valor ímpar: "))
    except ValueError:
        print("O valor tem de ser um número inteiro.")
        return
    #Verifica se k é um número e não é uma letra ou um símbolo.
    max = min(len (matriz), len(matriz[0]))
    #É o valor máximo da linha e da coluna
    if k % 2 != 0 and k >= 1 and k <= max:
        return k
    #Verifica se é ímpar, maior ou igual a 1 e menor ou igual ao máximo.
    else:
        print (f"K inválido: tem de ser um número ímpar, no mínimo 1 e no máximo {max}.")
        return 

def media_janela(matriz, r, c, k):
    """O objetivo desta função é devolver o valor medio de uma janela"""
    suma = 0
    cuenta = 0
    #Servem para serem atualizadas posteriormente
    for i in range (r, r+k):
        for j in range (c, c+k):
            #Percorrem as linhas e as colunas, verificando k por k.
            if matriz[i][j] != -1:
                #O -1 é omitido nas equações seguintes.
                suma += matriz[i][j]
                #Total das somas de cada janela
                cuenta += 1
                #Serve para calcular a média.
    if cuenta == 0:
        return None
    else:
        return suma/cuenta
    #Media

def localizar_torre(matriz, k):
    """Esta função serve para localizar a janela correta e a posição da torre"""
    mejor_media = None
    mejor_pos = None
    #Servem para serem atualizadas posteriormente
    linhas = len(matriz)
    colunas = len(matriz[0])
    for i in range (linhas - k+1):
        for j in range (colunas - k+1):
            #Percorrem todas as posições na matriz, i percorre de norte a sul e j de oeste para o leste.
            media = media_janela(matriz, i, j, k)
            #Aqui chamo a função
            if media is not None:
                media = round(media, 2)
                #Esta linha arredonda para duas casas decimais.
                if mejor_media is None or media > mejor_media:
                #Esta é a linha que determina se a janela ficará virada para norte ou para oeste.
                #Em caso de empate, optar pelo primeiro resultado favorece mais o norte e, se ficarem na mesma linha, favorece mais o oeste.
                     mejor_media = media
                     mejor_pos = (i + k // 2, j + k // 2)
                     #K//2 calcula metade do tamanho da venda, e i e j servem para determinar a linha e a coluna centrais.
    return mejor_pos, mejor_media

def torre_vigilancia (matriz):
    """Esta es la funcion principal"""
    k = pedir_k(matriz)
    #k passa pela função pedir_ k
    if k is None:
        return
    pos, media = localizar_torre(matriz, k)
    #Esta linea recoge el valor de mejor_pos y mejor_media.
    if pos is None:
        print ("Não existe uma localização adequada para a torre de vigilância.")
    else:
        print(f"Torre de vigilância em {pos}")
        print(f"Média da janela: {media:.2f}")
    



def encontrar_grupos(matriz, nivel_limite):
    """Encontra os grupos de combustível da matriz (tarefa 12).

    Um grupo é formado por células com nível igual ou superior
    ao limite escolhido, ligadas horizontal ou verticalmente.
    """

    # Definir a ordem dos níveis de combustível.
    niveis = ["L", "M", "H", "V", "X"]

    # Verificar se o nível introduzido é válido.
    if nivel_limite not in niveis:
        return None

    # Obter a posição do nível limite na lista.
    limite = niveis.index(nivel_limite)

    # Criar o mapa com os símbolos dos níveis de risco.
    mapa = criar_mapa_risco(matriz)

    # Obter o número de linhas da matriz.
    linhas = len(mapa)

    # Se a matriz estiver vazia, não existem grupos.
    if linhas == 0:
        return {
            "numero_grupos": 0,
            "tamanhos": [],
            "maior_tamanho": 0,
            "primeira_celula_maior": None
        }

    # Obter o número de colunas.
    colunas = len(mapa[0])

    # Criar uma matriz de controlo para identificar
    # as células que já foram visitadas.
    visitadas = []

    for i in range(linhas):
        nova_linha = []

        for j in range(colunas):
            nova_linha.append(False)

        visitadas.append(nova_linha)

    # Lista que vai guardar todos os grupos encontrados.
    grupos = []

    # Percorrer a matriz da esquerda para a direita
    # e de cima para baixo.
    for i in range(linhas):
        for j in range(colunas):

            # Obter o nível da célula atual.
            nivel = mapa[i][j]

            # Verificar se a célula pertence a um grupo.
            if nivel != "." and niveis.index(nivel) >= limite:

                # Só iniciar um novo grupo se a célula
                # ainda não tiver sido visitada.
                if not visitadas[i][j]:

                    # Criar uma lista para guardar as células
                    # pertencentes ao grupo atual.
                    grupo = []

                    # Criar uma lista de posições por explorar.
                    pendentes = [(i, j)]

                    # Marcar a célula inicial como visitada.
                    visitadas[i][j] = True

                    # Continuar enquanto existirem posições
                    # por analisar.
                    while len(pendentes) > 0:

                        # Retirar a última posição da lista.
                        linha, coluna = pendentes.pop()

                        # Adicionar a posição ao grupo.
                        grupo.append((linha, coluna))

                        # Definir as quatro direções possíveis:
                        # cima, baixo, esquerda e direita.
                        vizinhos = [
                            (linha - 1, coluna),
                            (linha + 1, coluna),
                            (linha, coluna - 1),
                            (linha, coluna + 1)
                        ]

                        # Analisar os quatro vizinhos.
                        for nova_linha, nova_coluna in vizinhos:

                            # Verificar se o vizinho está dentro
                            # dos limites da matriz.
                            if (0 <= nova_linha < linhas and
                                0 <= nova_coluna < colunas):

                                # Obter o nível do vizinho.
                                nivel_vizinho = mapa[nova_linha][nova_coluna]

                                # Verificar se o vizinho pode
                                # pertencer ao grupo.
                                if (not visitadas[nova_linha][nova_coluna]
                                    and nivel_vizinho != "."
                                    and niveis.index(nivel_vizinho) >= limite):

                                    # Marcar o vizinho como visitado.
                                    visitadas[nova_linha][nova_coluna] = True

                                    # Adicionar o vizinho às posições
                                    # que ainda precisam de ser analisadas.
                                    pendentes.append((nova_linha, nova_coluna))

                    # Depois de encontrar todas as células
                    # ligadas, guardar o grupo completo.
                    grupos.append(grupo)

    # Criar uma lista com o tamanho de cada grupo.
    tamanhos = []

    for grupo in grupos:
        tamanhos.append(len(grupo))

    # Ordenar os tamanhos por ordem decrescente.
    tamanhos.sort(reverse=True)

    # Inicializar os dados do maior grupo.
    maior_tamanho = 0
    primeira_celula_maior = None

    # Percorrer os grupos pela ordem em que foram encontrados.
    for grupo in grupos:

        # Obter o tamanho do grupo atual.
        tamanho = len(grupo)

        # Atualizar apenas quando encontramos um grupo maior.
        # Assim, em caso de empate, fica o primeiro encontrado.
        if tamanho > maior_tamanho:

            maior_tamanho = tamanho

            # Guardar a primeira célula do grupo.
            primeira_celula_maior = grupo[0]

    # Devolver os resultados da análise.
    return {
        "numero_grupos": len(grupos),
        "tamanhos": tamanhos,
        "maior_tamanho": maior_tamanho,
        "primeira_celula_maior": primeira_celula_maior
    }

