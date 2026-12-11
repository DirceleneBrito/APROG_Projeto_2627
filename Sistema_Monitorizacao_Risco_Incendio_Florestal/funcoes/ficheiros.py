
# Permite trabalhar com caminhos de ficheiros e pastas.
from pathlib import Path

# Permite converter texto em datas e horas.
from datetime import datetime

# Importa a função que compara duas matrizes.
from funcoes.estatisticas import comparar_medicoes



def Load(filename):

    # Tento abrir o ficheiro indicado só para leitura ("r")
    try:
        f = open(filename, "r")

    # Leio todas as linhas do ficheiro e guardo-as numa lista chamada lines
        lines = f.readlines()

    # Fecho o ficheiro depois de terminar a leitura
        f.close()

    except FileNotFoundError:
        # Apresento uma mensagem se o ficheiro não existir
        print("Erro: ficheiro não encontrado.")
        return None
    
    # Verifico se o ficheiro tem pelo menos o cabeçalho e as dimensões
    if len(lines) < 2:
        print("Erro: ficheiro incompleto.")
        return None

    # Retiro o \n do cabeçalho e guardo o texto limpo
    first_line = lines[0].strip()

    # Separo a região, a data e a hora através dos pontos e vírgulas
    header = first_line.split(";")

    # Verifico se o cabeçalho tem três elementos
    if len(header) != 3:
        print("Erro: cabeçalho inválido.")
        return None

    # Guardo a região, a data e a hora
    region = header[0].strip()
    date = header[1].strip()
    time = header[2].strip()

    # Separo as dimensões indicadas na segunda linha
    dims = lines[1].split()

    # Verifico se existem exatamente duas dimensões inteiras
    if len(dims) != 2 or not all(value.isdigit() for value in dims):
        print("Erro: dimensões inválidas.")
        return None

    # Converto as dimensões de texto para números inteiros
    n_rows = int(dims[0])
    n_columns = int(dims[1])

        # Verifico se o número de linhas está entre 0 e 30
    if n_rows > 30:
        print("Erro: o número de linhas excede o máximo permitido (30).")
        return None

    # Verifico se o número de linhas de dados corresponde ao indicado
    if len(lines[2:]) != n_rows:
        print("Erro: número de linhas incorreto.")
        return None

    # Crio uma matriz vazia para guardar os dados
    matrix = []

    # Percorro todas as linhas do ficheiro a partir da terceira linha
    for line in lines[2:]:

        # Separo os valores de cada linha através dos espaços
        row = line.split()

        # Verifico se a quantidade de valores corresponde ao número de colunas
        if len(row) != n_columns:
            print("Erro: número de valores incorreto numa linha.")
            return None

        # Tento converter todos os valores para números inteiros
        try:
            row = [int(value) for value in row]

        except ValueError:
            print("Erro: existem valores que não são inteiros.")
            return None

        # Verifico se todos os valores são -1 ou estão entre 0 e 1000
        if any(value != -1 and (value < 0 or value > 1000) for value in row):
            print("Erro: valor fora do intervalo permitido (-1 ou 0 a 1000).")
            return None

        # Adiciono a linha à matriz
        matrix.append(row)

    # Mostro a informação do ficheiro carregado
    print(f"Loaded '{region}' ({date} {time}), {n_rows} x {n_columns} cells.")

    # Devolvo o cabeçalho e a matriz
    return region, date, time, matrix


def evolucao_varios_dias(caminho_pasta):
    """Analisa a evolução do risco através de vários ficheiros .txt."""

    # Converte o caminho recebido numa representação Path.
    pasta = Path(caminho_pasta)

    # Verifica se a pasta existe e se é realmente uma pasta.
    if not pasta.exists() or not pasta.is_dir():
        print("Erro: a pasta indicada não existe.")
        return

    # Procura todos os ficheiros com extensão .txt na pasta.
    ficheiros = list(pasta.glob("*.txt"))

    # Verifica se foram encontrados ficheiros.
    if len(ficheiros) == 0:
        print("Erro: não existem ficheiros .txt na pasta.")
        return

    # Lista que vai guardar todas as medições carregadas.
    medicoes = []

    # Percorre todos os ficheiros encontrados.
    for ficheiro in ficheiros:

        # Carrega os dados do ficheiro através da função Load().
        resultado = Load(str(ficheiro))

        # Verifica se o carregamento foi bem-sucedido.
        if resultado is None:
            print("Erro ao carregar o ficheiro:", ficheiro.name)
            return

        # Separa os dados devolvidos pela função Load().
        regiao = resultado[0]
        data = resultado[1]
        hora = resultado[2]
        matriz = resultado[3]

        # Junta a data e a hora e converte-as num objeto datetime.
        try:
            data_hora = datetime.strptime(
                data + " " + hora,
                "%Y/%m/%d %H:%M"
            )
        except (ValueError, TypeError):
            print("Erro: data ou hora inválida no ficheiro:", ficheiro.name)
            return

        # Guarda todas as informações desta medição.
        medicoes.append({
            "ficheiro": ficheiro.name,
            "regiao": regiao,
            "data": data,
            "hora": hora,
            "data_hora": data_hora,
            "matriz": matriz
        })

    # Ordena as medições pela data e hora, da mais antiga para a mais recente.
    medicoes.sort(key=lambda medicao: medicao["data_hora"])

    # Utiliza a primeira matriz como referência para verificar as dimensões.
    matriz_referencia = medicoes[0]["matriz"]

    # Obtém o número de linhas da matriz de referência.
    numero_linhas = len(matriz_referencia)

    # Obtém o número de colunas.
    if numero_linhas > 0:
        numero_colunas = len(matriz_referencia[0])
    else:
        numero_colunas = 0

    # Verifica se todas as matrizes têm as mesmas dimensões.
    for medicao in medicoes:

        matriz = medicao["matriz"]

        # Verifica se o número de linhas é igual.
        if len(matriz) != numero_linhas:
            print(
                "Erro: dimensões diferentes no ficheiro:",
                medicao["ficheiro"]
            )
            return

        # Verifica se o número de colunas é igual em todas as linhas.
        for linha in matriz:
            if len(linha) != numero_colunas:
                print(
                    "Erro: dimensões diferentes no ficheiro:",
                    medicao["ficheiro"]
                )
                return

    # Apresenta a lista de medições por ordem cronológica.
    print("\nMedições por ordem cronológica:")

    for i in range(len(medicoes)):
        medicao = medicoes[i]

        print(
            "  " + str(i + 1) + ". "
            + medicao["data"] + " "
            + medicao["hora"] + " ("
            + medicao["ficheiro"] + ")"
        )

    # Compara cada medição com a medição seguinte.
    print("\nAlterações entre medições consecutivas:")

    for i in range(len(medicoes) - 1):

        # Obtém a medição atual e a seguinte.
        medicao_inicial = medicoes[i]
        medicao_final = medicoes[i + 1]

        # Compara as duas matrizes.
        resultados = comparar_medicoes(
            medicao_inicial["matriz"],
            medicao_final["matriz"]
        )

        # Apresenta a percentagem de células que mudaram de nível.
        print(
            "\nAlteração "
            + medicao_inicial["data"] + " "
            + medicao_inicial["hora"] + " -> "
            + medicao_final["data"] + " "
            + medicao_final["hora"] + ": "
            + str(resultados["percentagem_alteracao"])
            + "% das células mudaram de nível"
        )

    # Obtém a primeira e a última medição cronológica.
    primeira = medicoes[0]
    ultima = medicoes[-1]

    # Compara a primeira medição com a última.
    resultados_finais = comparar_medicoes(
        primeira["matriz"],
        ultima["matriz"]
    )

    # Apresenta os três maiores aumentos de valor.
    print("\nTrês maiores aumentos entre a primeira e a última medição:")

    maiores_aumentos = resultados_finais["maiores_aumentos"]

    # Verifica se foram encontrados aumentos positivos.
    if len(maiores_aumentos) == 0:
        print("Não foram encontrados aumentos de valor.")
    else:

        # Apresenta a linha, a coluna e o aumento de cada célula.
        for linha, coluna, aumento in maiores_aumentos:
            print(
                "  (" + str(linha) + ", "
                + str(coluna) + "): +" + str(aumento)
            )
