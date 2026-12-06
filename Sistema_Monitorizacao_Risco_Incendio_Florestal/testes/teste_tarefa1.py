# Importo ferramentas para localizar a pasta principal do projeto
import sys
from pathlib import Path

# Localizo a pasta principal do projeto
pasta_projeto = Path(__file__).resolve().parents[1]

# Adiciono a pasta principal ao caminho de pesquisa
sys.path.append(str(pasta_projeto))

# Importo a função Load
from funcoes.ficheiros import Load

# Indico o caminho do ficheiro Valbom.txt
filename = pasta_projeto / "dados" / "Valbom.txt"

# Verifico se o ficheiro existe
print("Ficheiro encontrado:", filename.exists())
print("Caminho:", filename)

# Testo o carregamento
result = Load(str(filename))

# Mostro os dados carregados
print(result)

# Tento carregar outro ficheiro
outro_ficheiro = pasta_projeto / "dados" / "Outro.txt"
new_data = Load(str(outro_ficheiro))

# Só atualizo os dados se o novo ficheiro for válido
if new_data is not None:
    result = new_data

# Mostro os dados atuais
print(result)
