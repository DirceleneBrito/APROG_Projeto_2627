
# Permite trabalhar com caminhos de ficheiros e pastas.
from pathlib import Path

# Permite converter texto em datas e horas.
from datetime import datetime

# Importa a função que compara duas matrizes.
from funcoes.estatisticas import comparar_medicoes



def Load(filename):
    """
    Carrega os dados de um ficheiro de monitorização.

    Se o ficheiro for válido, devolve:
    região, data, hora e matriz.

    Se existir algum erro, apresenta a mensagem correspondente
    e devolve None, sem carregar dados parcialmente.
    """

    # Tentar abrir o ficheiro para leitura.
    try:
        with open(filename, "r", encoding="utf-8") as f:

            # Ler todas as linhas do ficheiro.
            lines = f.readlines()

    except FileNotFoundError:
        # Informar que o ficheiro não existe.
        print("Erro: ficheiro não encontrado. Nada foi carregado.")
        return None

    except OSError:
        # Informar que ocorreu um problema ao abrir o ficheiro.
        print("Erro: não foi possível abrir o ficheiro. Nada foi carregado.")
        return None

    # Verificar se o ficheiro contém pelo menos o cabeçalho
    # e a linha com as dimensões da matriz.
    if len(lines) < 2:
        print("Erro: ficheiro incompleto. Nada foi carregado.")
        return None

    # Retirar espaços e mudanças de linha do cabeçalho.
    primeira_linha = lines[0].strip()

    # Separar a região, a data e a hora.
    cabecalho = primeira_linha.split(";")

    # Verificar se o cabeçalho tem exatamente três elementos.
    if len(cabecalho) != 3:
        print("Erro: cabeçalho inválido. Nada foi carregado.")
        return None

    # Guardar a região, a data e a hora.
    regiao = cabecalho[0].strip()
    data = cabecalho[1].strip()
    hora = cabecalho[2].strip()

    # Verificar se a data e a hora têm o formato correto.
    try:
        datetime.strptime(data + " " + hora, "%Y/%m/%d %H:%M")
    except ValueError:
        print("Erro: data ou hora inválida. Nada foi carregado.")
        return None

    # Separar os valores da linha das dimensões.
    dimensoes = lines[1].split()

    # Verificar se existem exatamente duas dimensões inteiras.
    if len(dimensoes) != 2 or not all(valor.isdigit() for valor in dimensoes):
        print("Erro: dimensões inválidas. Nada foi carregado.")
        return None

    # Converter as dimensões para números inteiros.
    numero_linhas = int(dimensoes[0])
    numero_colunas = int(dimensoes[1])

    # Verificar se o número de linhas respeita o limite permitido.
    if numero_linhas > 30:
        print("Erro: número de linhas superior a 30. Nada foi carregado.")
        return None

    # Verificar se o número de linhas de dados corresponde
    # ao número indicado nas dimensões.
    if len(lines[2:]) != numero_linhas:
        print("Erro: número de linhas incorreto. Nada foi carregado.")
        return None

    # Criar uma matriz vazia para guardar os dados.
    matriz = []

    # Percorrer as linhas da matriz.
    for indice, linha in enumerate(lines[2:], start=2):

        # Separar os valores da linha.
        valores = linha.split()

        # Verificar se a quantidade de valores corresponde
        # ao número de colunas indicado.
        if len(valores) != numero_colunas:
            print(
                f"Erro: a linha {indice} tem {len(valores)} "
                f"valores em vez de {numero_colunas}. "
                "Nada foi carregado."
            )
            return None

        # Tentar converter os valores para números inteiros.
        try:
            valores = [int(valor) for valor in valores]

        except ValueError:
            print(
                f"Erro: a linha {indice} contém valores não inteiros. "
                "Nada foi carregado."
            )
            return None

        # Verificar se os valores são -1 ou estão entre 0 e 1000.
        if any(
            valor != -1 and (valor < 0 or valor > 1000)
            for valor in valores
        ):
            print(
                f"Erro: valor fora do intervalo permitido na linha "
                f"{indice}. Nada foi carregado."
            )
            return None

        # Adicionar a linha validada à matriz.
        matriz.append(valores)

    # Apresentar a mensagem de sucesso em português.
    print(
        f"Carregado '{regiao}' ({data} {hora}), "
        f"{numero_linhas} x {numero_colunas} células."
    )

    # Devolver todos os dados carregados.
    return regiao, data, hora, matriz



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
