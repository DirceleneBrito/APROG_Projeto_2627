# Sistema de Monitorização do Risco de Incêndios Florestais

Projeto de Algoritmos e Programação – 2026/27

## Objetivo
Ler uma matriz de risco de incêndio, classificar as células, apresentar estatísticas e executar análises/simulações descritas no enunciado.

## Requisitos
- Python 3
- Não são necessárias bibliotecas externas.
- Executar a partir da pasta principal: `python main.py`

## Estrutura
- `main.py`: ponto de entrada e ciclo principal do programa.
- `funcoes/`: funções organizadas por responsabilidade/tarefa.
- `dados/`: ficheiros de entrada de exemplo.
- `testes/`: testes manuais e casos de teste.
- `documentacao/`: decisões de implementação e distribuição de tarefas.

## Regras de desenvolvimento
1. Cada função recebe os dados de que precisa por parâmetros; evitar variáveis globais.
2. As funções de cálculo devem, sempre que possível, devolver resultados. A apresentação no ecrã fica no menu/na interface.
3. Não alterar a matriz original quando o enunciado pede explicitamente uma cópia (por exemplo, tarefa 14 e tarefa 16).
4. Usar índices `(linha, coluna)`, começando em zero.
5. O valor `-1` representa uma célula não combustível.
6. Antes de integrar código de outro membro, executar os testes desse módulo.
7. Não usar bibliotecas/técnicas que não tenham sido lecionadas sem as explicar na apresentação.

## Estado
Esta é a estrutura inicial. As funções com `TODO` devem ser implementadas e testadas pelo grupo.
