# Decisões de implementação

### 1. Organização e comunicação entre funções

- O ficheiro `main.py` funciona como ponto de entrada do programa e inicia o menu principal.
- O ficheiro `menu.py` apresenta as opções e encaminha o utilizador para as tarefas implementadas.
- Cada tarefa é desenvolvida no respetivo módulo dentro da pasta `funcoes`.
- A comunicação entre as tarefas é feita através de funções e de um dicionário chamado `estado`, evitando a utilização de variáveis globais.
- O dicionário `estado` guarda a matriz, a região, a data e a hora da medição.

Carlos Jacinto
Tarefas 1, 6 e 14
ficheiros.py — tarefa 1
faixas.py — tarefas 6 e 14

Vítor Tello
Tarefas 2, 7 e 15
matriz.py — tarefa 2
analise.py — tarefa 7
percursos.py — tarefa 15

Guilherme Saraiva
Tarefas 3, 9 e 13
matriz.py — tarefa 3
incendio.py — tarefa 9
relatorio.py — tarefa 13

Anael Silva
Tarefas 4, 8 e 11
matriz.py — tarefa 4
incendio.py — tarefa 8
percursos.py — tarefa 11

Dircelene Brito
Tarefas 5, 10, 12 e 16
estatisticas.py — tarefa 5 e parte da 10
ficheiros.py — parte da tarefa 10
analise.py — tarefa 12
incendio.py — parte da tarefa 16

### 2. Leitura e armazenamento dos dados

- A leitura dos ficheiros é realizada pela função `Load()`, implementada no módulo `ficheiros.py`.
- Esta função abre o ficheiro, interpreta o cabeçalho, obtém as dimensões e constrói a matriz com os valores inteiros.
- A função devolve a região, a data, a hora e a matriz.
- As tarefas seguintes utilizam a matriz devolvida por `Load()`, não precisando de voltar a abrir ou interpretar o ficheiro.
- O ficheiro de teste utilizado pelo menu encontra-se na pasta `dados` e tem o nome `Valbom.txt`.

### 3. Tratamento e apresentação das matrizes

- As matrizes são representadas em Python através de listas de listas.
- A função `mostrar_matriz()`, implementada no módulo `matriz.py`, apresenta os valores alinhados à direita.
- O valor `-1`, que representa uma célula não combustível, é apresentado como `--`.
- A apresentação da matriz não deve alterar os dados originais.
- Devem ser considerados os casos de matrizes vazias (`[]`) e matrizes com linhas sem colunas (`[[], []]`).

### 4. Construção do mapa de risco — Tarefa 3

- A função responsável pela construção do mapa de risco recebe uma matriz, e não o caminho de um ficheiro.
- A classificação dos valores é realizada através de uma função auxiliar.
- A partir da matriz original, é construída uma nova matriz constituída pelos símbolos correspondentes aos níveis de risco:
  - L: 0 a 19;
  - M: 20 a 39;
  - H: 40 a 59;
  - V: 60 a 79;
  - X: 80 ou superior;
  - .: célula não combustível (-1).
- A matriz original não deve ser alterada.
- O mapa de risco é devolvido como uma nova lista de listas.

### 5. Arredondamentos

- Na Tarefa 4, será utilizado o arredondamento ao inteiro mais próximo, com as metades arredondadas para cima, conforme exigido pelo enunciado.
- Nas tarefas que apresentam percentagens ou médias com duas casas decimais, os resultados serão apresentados com essa precisão.
- Na Tarefa 7, as médias das janelas serão arredondadas a duas casas decimais antes de serem comparadas.
- Não será aplicada automaticamente a regra de arredondamento da Tarefa 4 a todos os restantes cálculos.

### 6. Matrizes sem células combustíveis

- As células com valor -1 são consideradas não combustíveis e são ignoradas nos cálculos que envolvem células combustíveis.
- Não serão realizadas divisões por zero.
- Quando não existirem células combustíveis, as percentagens serão consideradas 0%.
- Nas tarefas que calculam médias ou valores máximos, será apresentado N/A quando não existirem valores combustíveis.
- Na Tarefa 7, se não existir nenhuma janela válida, será apresentada a mensagem «Nenhuma localização adequada.».

Estas regras constituem decisões de implementação do grupo para os casos não especificados diretamente no enunciado.

### 7. Ordem dos vizinhos e critérios de desempate

- Nas tarefas que utilizam movimentos em quatro direções, serão consideradas as direções Norte, Este, Sul e Oeste.
- Nas tarefas que utilizam as oito direções, serão consideradas as direções Norte, Nordeste, Este, Sudeste, Sul, Sudoeste, Oeste e Noroeste.
- Na Tarefa 8, a propagação será calculada simultaneamente a partir do estado da matriz no início de cada passo.
- Na Tarefa 7, em caso de empate entre médias arredondadas a duas casas decimais, será escolhida a janela mais a norte e, persistindo o empate, a mais a oeste.
- Na Tarefa 11, em caso de empate entre células da fronteira com a mesma distância mínima, será escolhida a primeira na ordem por linhas.
- Na Tarefa 12, se existirem vários grupos com o maior tamanho, será escolhido o primeiro na ordem por linhas.
- Na Tarefa 14, em caso de empate, será escolhida a célula mais a norte e, depois, a mais a oeste.
- Na Tarefa 15, em caso de empate entre percursos com perigo mínimo, será escolhido o percurso que termine na célula da fronteira Este com o menor índice de linha.

### 8. Formato das mensagens

- As mensagens apresentadas ao utilizador serão escritas em português.
- Serão respeitadas as mensagens e os formatos de saída indicados no enunciado.
- As mensagens de erro devem identificar claramente o problema ocorrido.
- O menu apresentará apenas as tarefas já implementadas e testadas.

### 9. Algoritmos de percurso e agrupamento

**Tarefa 11 — Percurso de evacuação mais curto**

- Será utilizado o algoritmo BFS (procura em largura), para encontrar um percurso com o menor número de passos.
- Apenas serão permitidas células dos níveis L e M.
- Serão considerados movimentos nas quatro direções: Norte, Este, Sul e Oeste.
- Em caso de empate entre células da fronteira, será escolhida a primeira na ordem por linhas.

**Tarefa 12 — Grupos de combustível**

- Será utilizado o algoritmo DFS (procura em profundidade) para identificar os grupos de células conexas.
- Serão consideradas células cujo nível seja igual ou superior ao nível limite introduzido.
- A ligação entre células será feita apenas nas direções horizontal e vertical.
- Os tamanhos dos grupos serão apresentados por ordem decrescente.
- Em caso de empate no maior tamanho, será indicado o primeiro grupo na ordem por linhas.

**Tarefa 15 — Percurso de travessia mais seguro**

- Será utilizado o algoritmo de caminho de custo mínimo com critério minimax, através de uma adaptação do algoritmo de Dijkstra.
- O objetivo será minimizar o maior valor de risco encontrado ao longo do percurso.
- Apenas serão permitidas células combustíveis.
- Serão considerados movimentos nas quatro direções: Norte, Este, Sul e Oeste.
- Em caso de empate entre percursos com perigo mínimo, será escolhido o percurso que termine na célula da fronteira Este com o menor índice de linha.

### 10. Evolução do menu

- O menu principal será atualizado progressivamente.
- Uma tarefa só será adicionada ao menu depois de a respetiva função estar implementada e testada.
- Desta forma, o menu apresenta apenas funcionalidades disponíveis no programa.