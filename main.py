from utils import (
    limpar_tela,
    exibir_cabecalho
)

from gerenciador_demandas import menu


if __name__ == "__main__":
    limpar_tela()
    exibir_cabecalho("GERENCIADOR DE DEMANDAS")
    menu()