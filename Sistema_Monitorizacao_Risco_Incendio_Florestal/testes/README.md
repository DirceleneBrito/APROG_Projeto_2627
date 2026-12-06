# Testes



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
 