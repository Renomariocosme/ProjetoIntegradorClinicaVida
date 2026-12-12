
# ==========================================
# SISTEMA DE CADASTRO - CLÍNICA VIDA+
# ==========================================

pacientes = []


# 1. CADASTRAR PACIENTE
def cadastrar_paciente():

    print("\n=== CADASTRO DE PACIENTE ===")

    nome = input("Nome do paciente: ").strip()

    if not nome:
        print("Erro: o nome não pode ficar vazio!")
        return

    while True:
        try:
            idade = int(input("Idade: "))

            if idade < 0:
                print("A idade não pode ser negativa!")
                continue

            break

        except ValueError:
            print("Digite uma idade válida!")

    telefone = input("Telefone: ").strip()

    if not telefone:
        print("Erro: o telefone não pode ficar vazio!")
        return

    paciente = {
        "nome": nome,
        "idade": idade,
        "telefone": telefone
    }

    pacientes.append(paciente)

    print("\nPaciente cadastrado com sucesso!")


# 2. EXIBIR ESTATÍSTICAS
def exibir_estatisticas():

    print("\n=== ESTATÍSTICAS DA CLÍNICA ===")

    if not pacientes:
        print("Nenhum paciente cadastrado.")
        return

    total = len(pacientes)

    soma_idades = sum(p["idade"] for p in pacientes)

    media = soma_idades / total

    mais_novo = min(pacientes, key=lambda p: p["idade"])

    mais_velho = max(pacientes, key=lambda p: p["idade"])

    print(f"Total de pacientes: {total}")
    print(f"Idade média: {media:.1f} anos")

    print(
        f"Paciente mais novo: {mais_novo['nome']} "
        f"({mais_novo['idade']} anos)"
    )

    print(
        f"Paciente mais velho: {mais_velho['nome']} "
        f"({mais_velho['idade']} anos)"
    )


# 3. BUSCAR PACIENTE PELO NOME
def buscar_paciente():

    print("\n=== BUSCAR PACIENTE ===")

    nome_busca = input("Digite o nome do paciente: ").strip()

    if not nome_busca:
        print("Digite um nome para pesquisar.")
        return

    encontrados = [
        p for p in pacientes
        if nome_busca.casefold() in p["nome"].casefold()
    ]

    if encontrados:

        for paciente in encontrados:
            print("\nPaciente encontrado:")
            print(f"Nome: {paciente['nome']}")
            print(f"Idade: {paciente['idade']}")
            print(f"Telefone: {paciente['telefone']}")

    else:
        print("Paciente não encontrado.")


# 4. LISTAR TODOS OS PACIENTES
def listar_pacientes():

    print("\n=== PACIENTES CADASTRADOS ===")

    if not pacientes:
        print("Nenhum paciente cadastrado.")
        return

    for indice, paciente in enumerate(pacientes, start=1):

        print(f"\nPaciente {indice}")
        print(f"Nome: {paciente['nome']}")
        print(f"Idade: {paciente['idade']} anos")
        print(f"Telefone: {paciente['telefone']}")


# 5. MENU PRINCIPAL
while True:

    print("\n================================")
    print("     SISTEMA CLÍNICA VIDA+")
    print("================================")
    print("1. Cadastrar paciente")
    print("2. Ver estatísticas")
    print("3. Buscar paciente")
    print("4. Listar todos os pacientes")
    print("5. Sair")

    opcao = input("\nEscolha uma opção: ").strip()

    if opcao == "1":
        cadastrar_paciente()

    elif opcao == "2":
        exibir_estatisticas()

    elif opcao == "3":
        buscar_paciente()

    elif opcao == "4":
        listar_pacientes()

    elif opcao == "5":
        print("\nSistema encerrado. Até logo!")
        break

    else:
        print("\nOpção inválida! Escolha uma opção de 1 a 5.")

