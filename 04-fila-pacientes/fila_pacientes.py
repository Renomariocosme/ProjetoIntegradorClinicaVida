# Fila de atendimento da Clinica Vida+
fila = []

# Inserindo tres pacientes, CPFs ficticios apenas para desenvolvimento da atividade
pacientes = [
    {"nome": "Joao Silva", "cpf": "111.111.111-11"},
    {"nome": "Maria Santos", "cpf": "222.222.222-22"},
    {"nome": "Pedro Oliveira", "cpf": "333.333.333-33"}
]

# Adicionando pacientes ao final da fila
for paciente in pacientes:
    fila.append(paciente)

print("=== FILA INICIAL ===")

for paciente in fila:
    print(f"Nome: {paciente['nome']} | CPF: {paciente['cpf']}")

# Removendo o primeiro paciente
paciente_atendido = fila.pop(0)

print("\n=== PACIENTE EM ATENDIMENTO ===")
print(f"Nome: {paciente_atendido['nome']}")
print(f"CPF: {paciente_atendido['cpf']}")

# Exibindo os pacientes restantes
print("\n=== PACIENTES NA FILA ===")

for paciente in fila:
    print(f"Nome: {paciente['nome']} | CPF: {paciente['cpf']}")

print("\nTotal de pacientes aguardando:", len(fila))
