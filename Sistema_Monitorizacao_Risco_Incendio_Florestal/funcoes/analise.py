"""Análises espaciais e agrupamentos (tarefas 7 e 12)."""
#Tarefa 7
def pedir_k(matriz):
    """Esta função verifica se o valor k está correto"""
    try:
        k = int(input("Inserte el valor impar: "))
    except ValueError:
        print("El valor tiene que ser un numero")
        return
    #Verifica se k é um número e não é uma letra ou um símbolo.
    max = min(len (matriz), len(matriz[0]))
    #É o valor máximo da linha e da coluna
    if k % 2 != 0 and k >= 1 and k <= max:
        return k
    #Verifica se é ímpar, maior ou igual a 1 e menor ou igual ao máximo.
    else:
        print (f"Invalid K: it must be odd, at least 1 and at most {max}.")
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
        print ("No suitable location.")
    else:
        print(f"Watchtower at {pos}")
        print(f"Average of the window: {media:.2f}")
    


def encontrar_grupos(matriz, nivel_limite):
    """Encontra componentes ligadas horizontal/verticalmente (tarefa 12)."""
    # TODO: tamanhos decrescentes; desempate do maior por ordem de linhas.

