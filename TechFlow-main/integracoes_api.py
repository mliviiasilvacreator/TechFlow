
import json
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError


def consultar_cep(cep):
    """Consulta um CEP na API ViaCEP."""

    numeros = "".join(c for c in str(cep) if c.isdigit())

    if len(numeros) != 8:
        raise ValueError("O CEP deve conter exatamente 8 números.")

    try:
        url = f"https://viacep.com.br/ws/{numeros}/json/"
        requisicao = Request(
            url,
            headers={"User-Agent": "TechFlow/1.0"}
        )

        with urlopen(requisicao, timeout=15) as resposta:
            dados = json.loads(resposta.read().decode("utf-8"))

        if dados.get("erro"):
            raise ValueError("CEP não encontrado.")

        return dados

    except HTTPError as erro:
        raise Exception(f"Erro HTTP: {erro.code}") from erro
    except URLError as erro:
        raise Exception(f"Falha de conexão: {erro.reason}") from erro
    except (TimeoutError, OSError) as erro:
        raise Exception(f"Falha de conexão: {erro}") from erro
    except json.JSONDecodeError as erro:
        raise Exception("Resposta inválida da API ViaCEP.") from erro
    finally:
        print("Consulta de CEP finalizada.")


def consultar_dolar():
    """Consulta o dólar em duas APIs alternativas."""

    urls = [
        "https://economia.awesomeapi.com.br/json/last/USD-BRL",
        "https://open.er-api.com/v6/latest/USD"
    ]

    ultimo_erro = None

    try:
        for url in urls:
            try:
                requisicao = Request(
                    url,
                    headers={"User-Agent": "TechFlow/1.0"}
                )

                with urlopen(requisicao, timeout=15) as resposta:
                    dados = json.loads(resposta.read().decode("utf-8"))

                if "USDBRL" in dados:
                    return dados["USDBRL"]

                if dados.get("result") == "success":
                    cotacao = dados["rates"]["BRL"]
                    return {"bid": str(cotacao)}

            except Exception as erro:
                ultimo_erro = erro

        raise Exception(
            f"Não foi possível consultar o dólar: {ultimo_erro}"
        )

    finally:
        print("Consulta do dólar finalizada.")


def converter_brl_para_usd(valor_brl):
    """Converte reais para dólares usando uma cotação consultada."""

    if isinstance(valor_brl, bool) or not isinstance(valor_brl, (int, float)):
        raise ValueError("Digite um valor numérico.")

    if valor_brl < 0:
        raise ValueError("O valor não pode ser negativo.")

    cotacao = consultar_dolar()
    valor_dolar = float(cotacao["bid"])

    if valor_dolar <= 0:
        raise ValueError("Cotação do dólar inválida.")

    return round(valor_brl / valor_dolar, 2)


if __name__ == "__main__":

    print("=== CONSULTA DE CEP ===")

    try:
        cep = input("Digite o CEP: ")
        endereco = consultar_cep(cep)

        print("Logradouro:", endereco.get("logradouro"))
        print("Bairro:", endereco.get("bairro"))
        print("Cidade:", endereco.get("localidade"))
        print("Estado:", endereco.get("uf"))

    except Exception as erro:
        print("Não foi possível consultar o CEP:", erro)

    print("\n=== COTAÇÃO DO DÓLAR ===")

    try:
        dolar = consultar_dolar()
        print("Dólar:", dolar.get("bid"))

    except Exception as erro:
        print("Não foi possível consultar o dólar:", erro)
