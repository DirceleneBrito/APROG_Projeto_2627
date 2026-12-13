"""Algoritmos de percurso (tarefas extra 11 e 15)."""
from collections import deque
from funcoes.auxiliares import DIRECOES
from funcoes.matriz import classificar_valor

def percurso_evacuacao(matriz, aldeia):
    """Devolve ``(rota, passos)`` até à fronteira ou ``None`` se impossível.

    A rota contém tuplos (linha, coluna), desde a aldeia até ao destino.
    Em destinos equidistantes, escolhe a coordenada menor por ordem de linhas.
    """
    if not matriz or not matriz[0]:
        return None

    linhas = len(matriz)
    colunas = len(matriz[0])
    if any(len(linha) != colunas for linha in matriz):
        return None
    if (not isinstance(aldeia, tuple) or len(aldeia) != 2
            or not all(isinstance(valor, int) for valor in aldeia)):
        return None

    linha_inicial, coluna_inicial = aldeia
    if not (0 <= linha_inicial < linhas and 0 <= coluna_inicial < colunas):
        return None
    if classificar_valor(matriz[linha_inicial][coluna_inicial]) not in ("L", "M"):
        return None

    fila = deque([aldeia])
    visitadas = {aldeia}
    predecessores = {aldeia: None}
    distancias = {aldeia: 0}

    while fila:
        linha, coluna = fila.popleft()
        for direcao in DIRECOES.values():
            nova_linha = linha + direcao[0]
            nova_coluna = coluna + direcao[1]
            posicao = (nova_linha, nova_coluna)
            if not (0 <= nova_linha < linhas and 0 <= nova_coluna < colunas):
                continue
            if posicao in visitadas:
                continue
            if classificar_valor(matriz[nova_linha][nova_coluna]) not in ("L", "M"):
                continue
            visitadas.add(posicao)
            predecessores[posicao] = (linha, coluna)
            distancias[posicao] = distancias[(linha, coluna)] + 1
            fila.append(posicao)

    fronteiras = [posicao for posicao in visitadas
                  if posicao[0] == 0 or posicao[0] == linhas - 1
                  or posicao[1] == 0 or posicao[1] == colunas - 1]
    if not fronteiras:
        return None

    # A pesquisa completa recolhe todos os destinos alcançáveis; o mínimo
    # explicita o desempate por coordenadas, independentemente da ordem BFS.
    destino = min(fronteiras, key=lambda posicao: (distancias[posicao], posicao))
    rota = []
    atual = destino
    while atual is not None:
        rota.append(atual)
        atual = predecessores[atual]
    rota.reverse()
    return rota, len(rota) - 1


def encontrar_rota_evacuacao(matriz, aldeia):
    """Nome alternativo explícito para a função da Tarefa 11."""
    return percurso_evacuacao(matriz, aldeia)

#Tarefa 15
DIRECOES_2 = [(-1, 0), (0, 1), (1, 0), (0, -1)]

def lim_movimentos(matriz, limite):
    """O objetivo desta função é determinar quais as células que podem ser utilizadas."""
    linhas = len(matriz)
    colunas = len(matriz[0])
    utilizada = {}
    nova = []
    #«usada» é uma tabela para guardar as células já visualizadas e guardá-las; «nova» destina-se às células que vão ser utilizadas pela primeira vez.
    for r in range (linhas):
        if matriz[r][0] !=-1 and matriz [r][0] <= limite:
            #Esta condição «if» impede que as células cujo valor seja igual a -1 ou que excedam o limite de perigo sejam utilizadas.
            utilizada[(r,0)] = None
            nova.append((r,0))
   
    i=0
    while i < len(nova):
        r, c = nova[i]
        i += 1
    #A função destas linhas é verificar continuamente as células até que não reste nenhuma.
        for dr, dc in DIRECOES_2:
            nr = r + dr
            nc = c + dc
            #(nr, nc) é a célula vizinha numa das quatro direções.
            if 0 <= nr < linhas and 0 <= nc < colunas:
                #Garante que a vizinha está dentro da matriz.
                if (nr, nc) not in utilizada and matriz[nr][nc] != -1 and matriz[nr][nc] <= limite:
                    #A vizinha só é usada se ainda não foi visitada, não é -1 e não excede o limite.
                    utilizada[(nr, nc)] = (r, c)
                    nova.append((nr, nc))
    return utilizada

def percurso_correto(utilizada,destino):
    """O objetivo desta função é conseguir devolver o caminho escolhido corretamente.(utilizando o dicionário {utilizada})."""
    percurso = []
    atual = destino
    #Esta linha faz com que se comece a partir da última posição.
    while atual is not None:
        #Este ciclo faz com que as instruções se repitam até se voltar ao primeira posição.
        percurso.append(atual)
        atual = utilizada[atual]
        #O .append atualiza cada posição do percurso com as células registadas em atual.
        #«atual» passa a ser a célula anterior, pelo que o valor de «atual» muda e o novo valor seria também adicionado a «percurso».
    percurso.reverse()
    #Esta função faz com que os conjuntos que temos sejam rodados, pelo que o primeiro registado passa a ser o último, uma vez que foram guardados a partir da última posição.
    return percurso

def encontrar_caminho(matriz):
    """O objetivo desta função é determinar o nível mínimo de perigo para atravessar."""
    ultima = len(matriz[0]) - 1

    minimo = None
    maximo = None
    for linha in matriz:
        for valor in linha:
            if valor != -1:
                if minimo is None or valor < minimo:
                    minimo = valor
                if maximo is None or valor > maximo:
                    maximo = valor
                    #Isto encontra o valor mais baixo e o mais alto sem contar -1.

    if minimo is None:
        return None, None
        # Se a matriz só tem -1, não e possivel um caminho

    limite = minimo
    #Utiliza-se o risco mínimo para poder tentar todos os números.
    while limite <= maximo:
        anterior = lim_movimentos(matriz, limite)
        #Utilizam-se os valores obtidos no dicionário para saber em que células é possível pisar.
        for r in range(len(matriz)):
            if (r, ultima) in anterior:
                return limite, percurso_correto(anterior, (r, ultima))
            #Se a última coluna foi alcançada, devolve-se o limite e o percurso (a linha mais pequena tem prioridade).
        limite += 1
        
    return None, None    

def caminho_mais_seguro(matriz):
    """Função principal da tarefa 15."""
    perigo, percurso = encontrar_caminho(matriz)
    #perigo e percurso são os valores obtidos na função encontrar_caminho.
    if perigo is None:
        print("Não é possível atravessar.")
        return
    print(f"Risco mínimo: {perigo}")
    print("Percurso: " + " -> ".join(f"({r}, {c})" for r, c in percurso))    
