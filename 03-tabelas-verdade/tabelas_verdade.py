
from itertools import product

# Expressao logica da consulta normal
def consulta_normal(A, B, C, D):
    return (A and B and C) or (B and C and D)


# Expressao logica da emergencia
def emergencia(A, B, C, D):
    return C and (B or D)


# Geracao das tabelas-verdade
combinacoes = list(product([False, True], repeat=4))

total_normal = 0
total_emergencia = 0

print("TABELA-VERDADE - CONSULTA NORMAL")
print("A B C D | Resultado")

for A, B, C, D in combinacoes:

    resultado = consulta_normal(A, B, C, D)

    if resultado:
        total_normal += 1

    valores = [A, B, C, D]
    valores = ["V" if v else "F" for v in valores]

    print(*valores, "|", "V" if resultado else "F")


print("\nTABELA-VERDADE - EMERGENCIA")
print("A B C D | Resultado")

for A, B, C, D in combinacoes:

    resultado = emergencia(A, B, C, D)

    if resultado:
        total_emergencia += 1

    valores = [A, B, C, D]
    valores = ["V" if v else "F" for v in valores]

    print(*valores, "|", "V" if resultado else "F")


# Resumo dos resultados
print("\n=== RESUMO ===")
print("Total de combinacoes:", len(combinacoes))

print("Atendimentos normais permitidos:", total_normal)
print("Atendimentos normais recusados:", 16 - total_normal)

print("Emergencias permitidas:", total_emergencia)
print("Emergencias recusadas:", 16 - total_emergencia)


# Situacao pratica do enunciado
A = False
B = True
C = True
D = False

print("\n=== SITUACAO PRATICA ===")

print(
    "Consulta normal:",
    "Permitida" if consulta_normal(A, B, C, D)
    else "Nao permitida"
)

print(
    "Emergencia:",
    "Permitida" if emergencia(A, B, C, D)
    else "Nao permitida"
)
