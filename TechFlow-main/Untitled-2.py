
# gerenciador_demandas.py

# Lista para armazenar as demandas em memória
demandas = []


def cadastrar_demanda():
    """Cadastra uma nova demanda."""

    print("\n--- CADASTRAR DEMANDA ---")

    identificador = input("ID: ").strip()

    if not identificador:
        print("Erro: o ID não pode ficar vazio.")
        return

    # Verifica se o ID já existe
    for demanda in demandas:
        if demanda["id"] == identificador:
            print("Erro: ID já cadastrado.")
            return

    titulo = input("Título: ").strip()
    solicitante = input("Solicitante: ").strip()
    prioridade = input("Prioridade: ").strip()
    cep = input("CEP: ").strip()
    cidade = input("Cidade: ").strip()
    status = input("Status: ").strip()

    # Verifica se existem campos vazios
    campos = [
        titulo,
        solicitante,
        prioridade,
        cep,
        cidade,
        status
    ]

    if any(not campo for campo in campos):
        print("Erro: nenhum campo pode ficar vazio.")
        return

    nova_demanda = {
        "id": identificador,
        "titulo": titulo,
        "solicitante": solicitante,
        "prioridade": prioridade,
        "cep": cep,
        "cidade": cidade,
        "status": status
    }

    demandas.append(nova_demanda)

    print("Demanda cadastrada com sucesso!")


def listar_demandas():
    """Lista todas as demandas cadastradas."""

    print("\n--- LISTA DE DEMANDAS ---")

    if not demandas:
        print("Nenhuma demanda cadastrada.")
        return

    for demanda in demandas:
        print("-" * 40)

        for campo, valor in demanda.items():
            print(f"{campo.capitalize()}: {valor}")


def buscar_demanda():
    """Busca uma demanda pelo ID."""

    print("\n--- BUSCAR DEMANDA ---")

    identificador = input("Digite o ID: ").strip()

    if not identificador:
        print("Erro: informe um ID.")
        return

    for demanda in demandas:
        if demanda["id"] == identificador:
            print("Demanda encontrada:")

            for campo, valor in demanda.items():
                print(f"{campo.capitalize()}: {valor}")

            return

    print("Demanda não encontrada.")


def atualizar_status():
    """Atualiza o status de uma demanda."""

    print("\n--- ATUALIZAR STATUS ---")

    identificador = input("Digite o ID da demanda: ").strip()

    if not identificador:
        print("Erro: informe um ID.")
        return

    for demanda in demandas:
        if demanda["id"] == identificador:
            novo_status = input("Novo status: ").strip()

            if not novo_status:
                print("Erro: o status não pode ficar vazio.")
                return

            demanda["status"] = novo_status

            print("Status atualizado com sucesso!")
            return

    print("Demanda não encontrada.")


def excluir_demanda():
    """Exclui uma demanda pelo ID."""

    print("\n--- EXCLUIR DEMANDA ---")

    identificador = input("Digite o ID da demanda: ").strip()

    if not identificador:
        print("Erro: informe um ID.")
        return

    for demanda in demandas:
        if demanda["id"] == identificador:
            demandas.remove(demanda)

            print("Demanda excluída com sucesso!")
            return

    print("Demanda não encontrada.")


def menu():
    """Apresenta o menu principal do sistema."""

    while True:
        print("\n===== GERENCIADOR DE DEMANDAS =====")
        print("1 - Cadastrar demanda")
        print("2 - Listar demandas")
        print("3 - Buscar demanda")
        print("4 - Atualizar status")
        print("5 - Excluir demanda")
        print("0 - Sair")

        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            cadastrar_demanda()

        elif opcao == "2":
            listar_demandas()

        elif opcao == "3":
            buscar_demanda()

        elif opcao == "4":
            atualizar_status()

        elif opcao == "5":
            excluir_demanda()

        elif opcao == "0":
            print("Sistema encerrado.")
            break

        else:
            print("Opção inválida. Tente novamente.")


if __name__ == "__main__":
    menu()
