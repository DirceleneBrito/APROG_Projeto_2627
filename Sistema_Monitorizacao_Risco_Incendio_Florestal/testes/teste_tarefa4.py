from funcoes.matriz import ajustar_matriz


# Teste de ajuste com uma percentagem positiva.
matriz = [[12, 45, -1], [67, 8, 23]]
resultado = ajustar_matriz(matriz, 50)
esperado = [[18, 68, -1], [101, 12, 35]]
# assert compara o resultado com o esperado e assinala um erro se forem diferentes.
assert resultado == esperado

# Teste de ajuste com uma percentagem negativa.
resultado = ajustar_matriz(matriz, -50)
esperado = [[6, 23, -1], [34, 4, 12]]
assert resultado == esperado

# Teste em que os valores calculados seriam negativos.
resultado = ajustar_matriz(matriz, -200)
esperado = [[0, 0, -1], [0, 0, 0]]
assert resultado == esperado

# Teste de arredondamento das metades para cima.
resultado = ajustar_matriz([[5, 15, 25]], 10)
esperado = [[6, 17, 28]]
assert resultado == esperado

# Confirma que as células -1 e a matriz original são preservadas.
matriz_original = [[12, -1], [25, 30]]
copia_original = [[12, -1], [25, 30]]
resultado = ajustar_matriz(matriz_original, 25)
assert resultado[0][1] == -1
assert matriz_original == copia_original

# Teste com zero por cento: os valores combustíveis não mudam.
resultado = ajustar_matriz(matriz, 0)
esperado = [[12, 45, -1], [67, 8, 23]]
assert resultado == esperado

# Teste com uma percentagem decimal.
resultado = ajustar_matriz([[20]], 12.5)
esperado = [[23]]
assert resultado == esperado

print("Todos os testes da Tarefa 4 passaram.")
