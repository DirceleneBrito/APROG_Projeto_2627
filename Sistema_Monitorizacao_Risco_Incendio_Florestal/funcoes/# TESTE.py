#crio uma função que avalia se o risco é alto:
def high_risk(value):
    return value >= 40
# Teste: 90 é risco alto, 5 não é, e o -1 (célula não combustível) também não.
print(high_risk(90))
print(high_risk(5))
print(high_risk(-1))