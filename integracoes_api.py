
import json
from urllib.request import urlopen
from urllib.error import URLError, HTTPError


def consultar_cep(cep):
    """Consulta um CEP na API ViaCEP."""

    try:
        if not isinstance(cep, str):
            raise ValueError("O CEP deve ser informado como texto.")

        numeros = "".join(c for c in cep if c.isdigit())

        if len(numeros) != 8:
            raise ValueError("O CEP deve conter exatamente 8 números.")

        url = f"https://viacep.com.br/ws/{numeros}/json/"

        with urlopen(url, timeout=10) as resposta:
            dados = json.loads(resposta.read().decode("utf-8"))

        if not isinstance(dados, dict):
            raise ValueError("Resposta inválida da API ViaCEP.")

        if dados.get("erro"):
            raise ValueError("CEP não encontrado.")

        return dados

    except HTTPError as erro:
        raise Exception(f"Erro HTTP: {erro.code}") from erro

    except URLError as erro:
        raise Exception(
            "Sem conexão com a internet ou servidor indisponível."
        ) from erro

    except (TimeoutError, OSError):
        raise Exception("Falha de conexão ou tempo esgotado.")

    except json.JSONDecodeError:
        raise Exception("A API ViaCEP retornou dados inválidos.")

    finally:
        print("Consulta de CEP finalizada.")


def consultar_dolar():
    """Consulta a cotação do dólar na AwesomeAPI."""

    try:
        url = "https://economia.awesomeapi.com.br/json/last/USD-BRL"

        with urlopen(url, timeout=10) as resposta:
            dados = json.loads(resposta.read().decode("utf-8"))

        if not isinstance(dados, dict) or "USDBRL" not in dados:
            raise ValueError("Resposta inválida da AwesomeAPI.")

        return dados["USDBRL"]

    except HTTPError as erro:
        raise Exception(f"Erro HTTP: {erro.code}") from erro

    except URLError as erro:
        raise Exception(
            "Sem conexão com a internet ou servidor indisponível."
        ) from erro

    except (TimeoutError, OSError):
        raise Exception("Falha de conexão ou tempo esgotado.")

    except json.JSONDecodeError:
        raise Exception("A AwesomeAPI retornou dados inválidos.")

    finally:
        print("Consulta do dólar finalizada.")


if __name__ == "__main__":

    print("=== CONSULTA DE CEP ===")

    try:
        cep = input("Digite o CEP: ")
        endereco = consultar_cep(cep)

        print("Logradouro:", endereco.get("logradouro"))
        print("Bairro:", endereco.get("bairro"))
        print("Cidade:", endereco.get("localidade"))
        print("Estado:", endereco.get("uf"))

    except (ValueError, Exception) as erro:
        print("Não foi possível consultar o CEP:", erro)

    print("\n=== COTAÇÃO DO DÓLAR ===")

    try:
        dolar = consultar_dolar()

        print("Dólar:", dolar.get("bid"))
        print("Máxima:", dolar.get("high"))
        print("Mínima:", dolar.get("low"))

    except Exception as erro:
        print("Não foi possível consultar o dólar:", erro)

        
def converter_brl_para_usd(valor_brl):
    """Converte um valor em reais para dólares."""

    if valor_brl < 0:
        raise ValueError("O valor não pode ser negativo.")

    cotacao = consultar_dolar()
    valor_dolar = float(cotacao["bid"])

    if valor_dolar <= 0:
        raise ValueError("Cotação do dólar inválida.")

    return round(valor_brl / valor_dolar, 2)
def converter_brl_para_usd(valor_brl):
    """Converte um valor em reais para dólares."""

    if not isinstance(valor_brl, (int, float)):
        raise ValueError("Digite um valor numérico.")

    if valor_brl < 0:
        raise ValueError("O valor não pode ser negativo.")

    cotacao = consultar_dolar()
    valor_dolar = float(cotacao["bid"])

    if valor_dolar <= 0:
        raise ValueError("Cotação do dólar inválida.")

    return round(valor_brl / valor_dolar, 2)
