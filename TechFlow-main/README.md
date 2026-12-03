# TechFlow – Gerenciador de Demandas

## 1. Sobre o projeto

O **TechFlow** é um sistema desenvolvido em Python para cadastrar e gerenciar demandas de uma organização.

O objetivo é facilitar o registro das solicitações, organizar as demandas por prioridade e permitir o acompanhamento das informações de cada cadastro.

## 2. Funcionalidades

- Cadastro de demandas.
- Registro do título e do solicitante.
- Definição da prioridade da demanda.
- Registro de informações de endereço e CEP.
- Registro do valor estimado em reais (R$).
- Conversão do valor estimado de reais para dólares (US$), utilizando cotação de API externa.
- Organização e consulta das demandas.
- Filtro de listagem por prioridade, conforme implementação do sistema.

## 3. Estrutura de arquivos

O projeto está organizado nos seguintes arquivos:

| Arquivo | Descrição |
|---|---|
| `main.py` | Arquivo principal de execução do sistema. |
| `gerenciador_demandas.py` | Responsável pelo cadastro e gerenciamento das demandas. |
| `utils.py` | Reúne funções utilitárias e validações reutilizáveis. |
| `integracoes_api.py` | Realiza consultas às APIs externas de CEP e cotação do dólar. |
| `TESTES.md` | Documentação dos testes do projeto. |
| `README.md` | Documentação geral do projeto. |

## 4. Tecnologias e requisitos

- Python 3.
- Biblioteca `json` para leitura de dados no formato JSON.
- Biblioteca `urllib.request` para realizar requisições HTTP.
- Organização do código em módulos.
- Utilização de funções e Docstrings.
- Integração com a API ViaCEP.
- Integração com a AwesomeAPI para consulta da cotação do dólar.

## 5. Integrações externas

### ViaCEP

Utilizada para consultar informações de endereço a partir de um CEP.

Endereço: https://viacep.com.br/

### AwesomeAPI

Utilizada para consultar a cotação do dólar em relação ao real.

Endereço: https://economia.awesomeapi.com.br/

**Observação:** as consultas dependem de conexão com a internet e da disponibilidade dos serviços externos. Caso a consulta da cotação falhe, o sistema pode informar o erro sem impedir o cadastro da demanda.

## 6. Como executar o projeto

1. Instale o Python 3 no computador.
2. Abra a pasta `TechFlow-main` no Visual Studio Code.
3. Abra o terminal integrado.
4. Execute o comando:

```powershell
python main.py
```

5. Utilize as opções apresentadas no menu para cadastrar e consultar demandas.

Para testar separadamente as integrações externas, execute:

```powershell
python integracoes_api.py
```

## 7. Segurança e organização

O projeto utiliza bibliotecas nativas do Python para realizar as consultas externas, evitando a necessidade de instalar bibliotecas adicionais para essas integrações.

O código está separado em módulos para facilitar a manutenção e a reutilização das funções.

As consultas externas possuem tratamento de erros para situações como falhas de conexão, respostas inválidas e CEP não encontrado.

## 8. Limitações conhecidas

- As consultas às APIs dependem de conexão com a internet.
- A cotação do dólar pode ficar indisponível quando o serviço externo ou a conexão falhar.
- Os dados cadastrados são mantidos em memória durante a execução do programa; não há garantia de armazenamento permanente após o encerramento.

## 9. Conclusão

O TechFlow demonstra a aplicação de conceitos de programação em Python, modularização, documentação, tratamento de exceções e integração com APIs externas, oferecendo uma solução para organizar o cadastro e o acompanhamento de demandas.