# TESTES FUNCIONAIS – PROJETO TECHFLOW
## Etapa 12 – Sprint 2 – Versão Beta

**Objetivo:** Verificar o funcionamento das principais funcionalidades do sistema TechFlow.

### Matriz de testes

| Nº | Caso de teste | Entrada esperada | Resultado obtido |
|---|---|---|---|
| 01 | Cadastrar demanda | Dados válidos e ID 001 | Cadastro realizado com sucesso |
| 02 | Cadastrar sem título | Título vazio | Pendente de teste |
| 03 | Cadastrar valor negativo | -100 | Pendente de teste |
| 04 | Cadastrar valor inválido | Texto no lugar do número | Pendente de teste |
| 05 | Listar demandas | Opção 2 | Lista vazia na última verificação; precisa repetir o teste |
| 06 | Buscar demanda | ID 001 | Pendente de teste |
| 07 | Atualizar status | ID 001 e status Concluída | Pendente de confirmação |
| 08 | Excluir demanda | ID 001 | Pendente de teste |
| 09 | Filtrar prioridade | Prioridade Alta | Filtro funcionou corretamente |
| 10 | Converter BRL para USD | Valor de R$ 1.500,00 | Falha de conexão com a API externa |

### Análise dos resultados

Os testes realizados demonstraram que o cadastro de demandas e o filtro por prioridade estão funcionando.

Foram identificados dois pontos que precisam de correção ou validação:

- A conversão automática de reais para dólares apresentou falha de conexão com o serviço externo.
- A listagem apresentou mensagem de nenhuma demanda cadastrada, sendo necessária uma nova verificação.

Os demais cenários deverão ser executados e registrados antes da aprovação final.

### Correções necessárias

1. Verificar a conexão com a API de cotação do dólar.
2. Repetir o teste de listagem após cadastrar uma demanda.
3. Validar os campos obrigatórios e os valores numéricos.
4. Confirmar o funcionamento da busca, atualização e exclusão.

### Declaração de Code Freeze

O congelamento do código (Code Freeze) será realizado somente após a execução de todos os testes, correção das falhas identificadas e aprovação de 100% dos casos de teste.

**Status atual:** Versão Beta em validação.

**Projeto:** TechFlow  
**Etapa:** 12 – Sprint 2