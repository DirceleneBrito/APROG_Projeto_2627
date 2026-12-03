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

    # Verifico se as dimensões são positivas
    if n_rows <= 0 or n_columns <= 0:
        print("Erro: dimensões inválidas.")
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

        # Verifico se nenhum valor é negativo, exceto -1
        if any(value < 0 and value != -1 for value in row):
            print("Erro: valor negativo inválido.")
            return None

        # Adiciono a linha à matriz
        matrix.append(row)

    # Mostro a informação do ficheiro carregado
    print(f"Loaded '{region}' ({date} {time}), {n_rows} x {n_columns} cells.")

    # Devolvo o cabeçalho e a matriz
    return region, date, time, matrix


# APARTIR DAQUI SÃO SÓ TESTES PARA VER O PROGRAMA A FUNCIONAR, PODEM APAGAR SE QUISEREM

# Testo o carregamento do ficheiro Valbom.txt
result = Load("Valbom.txt")

# Mostro os dados carregados
print(result)

# Tento carregar um novo ficheiro
new_data = Load("Outro.txt")

# Só atualizo os dados se o novo ficheiro for válido
if new_data is not None:
    result = new_data

# Mostro os dados atuais
print(result)