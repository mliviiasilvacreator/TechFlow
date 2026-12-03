
import os


def limpar_tela():
    """Limpa a tela do terminal."""
    try:
        os.system("cls" if os.name == "nt" else "clear")
    except OSError:
        print("Não foi possível limpar a tela.")


def exibir_cabecalho(titulo):
    """Exibe um cabeçalho formatado."""
    try:
        print("=" * 40)
        print(str(titulo).center(40))
        print("=" * 40)
    except Exception:
        print("GERENCIADOR DE DEMANDAS")


def validar_texto(mensagem):
    """Solicita um texto obrigatório."""
    while True:
        try:
            texto = input(mensagem).strip()

            if texto:
                return texto

            print("Erro: o campo não pode ficar vazio.")

        except (ValueError, EOFError):
            print("Entrada inválida. Tente novamente.")


def validar_prioridade():
    """Valida Baixa, Média ou Alta."""
    prioridades = ["Baixa", "Média", "Alta"]

    while True:
        try:
            prioridade = input(
                "Digite a prioridade (Baixa, Média ou Alta): "
            ).strip().capitalize()

            if prioridade in prioridades:
                return prioridade

            print("Erro: escolha Baixa, Média ou Alta.")

        except (ValueError, EOFError):
            print("Entrada inválida. Tente novamente.")


def formatar_cep(cep):
    """Valida e formata um CEP."""
    if not isinstance(cep, str):
        raise ValueError("O CEP deve ser um texto.")

    numeros = "".join(
        caractere for caractere in cep
        if caractere.isdigit()
    )

    if len(numeros) != 8:
        raise ValueError("O CEP deve conter exatamente 8 números.")

    return f"{numeros[:5]}-{numeros[5:]}"
