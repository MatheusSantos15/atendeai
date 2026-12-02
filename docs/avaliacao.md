# Avaliação experimental do AtendeAI

> Documento intermediário do projeto acadêmico AtendeAI. Os dados apresentados são provenientes das execuções registradas pela equipe em novembro de 2026. As conclusões se limitam aos casos testados.

## 1. Objetivo da avaliação

Verificar se o AtendeAI responde corretamente a solicitações sobre uma pizzaria fictícia, seleciona as ferramentas adequadas de *Function Calling* e apresenta tempos de resposta compatíveis com o protótipo. Também buscamos identificar falhas operacionais e limitações do modelo/API.

## 2. Aplicação avaliada

- **Interface:** Streamlit (`app.py`).
- **Modelo e serviço:** `openai/gpt-oss-20b` por meio da Groq API.
- **Ferramentas:** `consultar_pedido`, `consultar_cardapio` e `consultar_info_empresa`.
- **Dados de referência:** dados fictícios definidos em Python (`database/delivery_data.py`), sem SQLite nesta etapa.
- **Executor experimental:** `motor.py` chamado por `tests/executar_lote.py`.

**Importante:** nesta etapa, o motor de testes e a interface ainda possuem fluxos próprios de integração com o LLM. A equivalência completa entre eles não foi validada; a unificação está planejada antes da avaliação final.

## 3. Metodologia

Foram elaborados **20 casos** em `tests/casos_teste.csv`, distribuídos entre consultas de pedidos, cardápio, informações da empresa, mensagens ambíguas e perguntas gerais/fora do escopo.

Para cada caso foram definidos previamente a pergunta, a ferramenta esperada (ou `nenhuma`) e o critério de resposta correta. Cada pergunta foi executada de forma independente, sem histórico de conversa anterior. O script registrou a resposta, o nome das ferramentas executadas, o tempo, os tokens e eventuais erros em arquivos CSV identificados por rodada.

A correção das respostas foi avaliada conforme os critérios previamente estabelecidos, conferindo as informações com a base fictícia. A seleção de ferramentas foi avaliada comparando a lista de ferramentas executadas com a esperada. Nos casos em que a API falhou antes de disponibilizar os dados, a seleção foi classificada como **não verificável**, não automaticamente como incorreta.

### Métricas

- **Taxa de conclusão:** execuções com resposta válida / total de tentativas.
- **Taxa de respostas corretas por tentativa:** casos corretos / total de tentativas, incluindo falhas de execução como insucessos.
- **Taxa de correção entre respostas concluídas:** respostas corretas / respostas concluídas e avaliadas.
- **Taxa de seleção correta observável:** seleções corretas / execuções em que a seleção pôde ser verificada.
- **Tempo médio:** média dos tempos das execuções concluídas; falhas são relatadas à parte.
- **Tokens médios:** média dos tokens registrados nas execuções concluídas.

Essas métricas usam denominadores diferentes e não devem ser confundidas.

## 4. Resultados da primeira rodada

A bateria inicial executou 20 casos, com intervalo configurado de **3 segundos** entre os testes.

| Indicador | Resultado |
|---|---:|
| Casos executados | 20 |
| Execuções concluídas | 16 |
| Falhas de execução | 4 |
| Taxa de conclusão | 80% (16/20) |
| Respostas corretas por tentativa | 80% (16/20) |
| Correção entre respostas concluídas | 100% (16/16) |
| Seleção correta observável | 100% (16/16) |
| Tempo médio das execuções concluídas | **0,73 s** |
| Tokens totais registrados nos sucessos | 16.922 |
| Tokens médios por execução concluída | 1.057,63 |

As quatro falhas ocorreram nos **casos 12, 13, 14 e 15**, todas com erro HTTP **429 (`RateLimitError`)** da Groq, relacionado ao limite de **8.000 tokens por minuto (TPM)** reportado pela API. Nesses casos, não houve resposta final nem evidência suficiente para classificar a ferramenta selecionada.

Os 16 casos concluídos atenderam aos critérios de correção definidos no conjunto inicial. Entre eles, o assistente consultou corretamente pedidos existentes e inexistentes, recuperou informações do cardápio, pediu esclarecimentos diante de mensagens incompletas e evitou informar uma previsão meteorológica sem fonte.

### Detalhe qualitativo

No caso 18 ("Você pode verificar isso para mim?"), o assistente presumiu que o assunto era um pedido e solicitou seu número. Embora não tenha chamado ferramentas indevidamente, essa interpretação é mais específica do que a pergunta justificava e deve ser registrada como limitação de tratamento de ambiguidades.

## 5. Rodada complementar

Foram executados novamente **apenas os casos 12 a 15**, agora com intervalo configurado de **20 segundos**.

| Caso | Objetivo | Ferramenta observada | Resultado | Tempo |
|---|---|---|---|---:|
| 12 | Verificar oferta de hambúrguer | `consultar_cardapio` | Correto | 0,97 s |
| 13 | Consultar horários | `consultar_info_empresa` | Correto | 1,04 s |
| 14 | Consultar tempo de preparo | `consultar_info_empresa` | Correto | 0,70 s |
| 15 | Consultar pagamentos | `consultar_info_empresa` | Correto | 0,57 s |

**Resumo:** 4/4 execuções concluídas, 4/4 respostas corretas e 4/4 seleções de ferramentas corretas; tempo médio de **0,82 s** e total de **5.773 tokens** registrados.

A repetição mostra que foi possível obter uma resposta adequada para cada um dos 20 casos previstos **ao longo das duas rodadas**. Isso **não** equivale a 100% de sucesso em uma única execução da bateria completa. Como os intervalos e os conjuntos de casos eram diferentes, não é possível atribuir causalmente a melhoria apenas ao maior intervalo, embora ele tenha reduzido a pressão sobre o limite da API.

## 6. Limitações e riscos

1. **Amostra pequena:** 20 casos permitem uma avaliação inicial, mas não representam todos os atendimentos possíveis.
2. **Dependência da Groq:** limites de tokens por minuto podem interromper requisições mesmo quando o código e as ferramentas estão corretos.
3. **Variabilidade do LLM:** o modelo pode produzir respostas ou chamadas de ferramentas diferentes em outras execuções.
4. **Dados simulados:** não existem pedidos reais, autenticação de clientes ou integração com serviços comerciais.
5. **Critérios binários:** avaliações `correto/incorreto` não capturam completamente clareza, utilidade ou respostas parcialmente corretas.
6. **Separação dos fluxos:** a interface Streamlit e o motor de testes ainda não compartilham inteiramente a mesma implementação.
7. **Falhas não observáveis:** nos erros 429, não é possível inferir se o modelo escolheria a ferramenta correta.

Nenhuma chave de API ou dado pessoal real deve ser inserido nos CSVs ou publicado no repositório.

## 7. Reprodução dos experimentos

Com as dependências instaladas e a variável `GROQ_API_KEY` configurada em `.env`, a partir da raiz do repositório:

```powershell
# Conferir os casos cadastrados
python -m tests.executar_testes

# Executar a bateria (gera novo CSV de resultados)
python -m tests.executar_lote --intervalo 20

# Executar casos específicos
python -m tests.executar_lote --ids 12 13 14 15 --intervalo 20

# Calcular as métricas de uma rodada
python -m tests.analisar_resultados "tests/resultados/NOME_REAL_DA_RODADA.csv"

# Gerar os gráficos de uma rodada
python -m tests.gerar_graficos "tests/resultados/NOME_REAL_DA_RODADA.csv"
```

Substitua o nome de exemplo pelo nome do CSV efetivamente gerado. A coluna `resposta_correta` dos resultados automáticos requer avaliação conforme os critérios estabelecidos. Preservar os arquivos originais de cada rodada é importante para auditoria dos resultados.

Os gráficos de execução, correção e tempos podem ser encontrados em `tests/resultados/graficos/`, conforme a configuração atual do script. Antes de publicar, confira se correspondem à rodada descrita.

## 8. Conclusão parcial e próximos passos

Os experimentos iniciais indicam que o AtendeAI conseguiu responder corretamente aos casos observáveis e selecionar as ferramentas esperadas. O principal problema operacional da primeira bateria foi o limite de tokens por minuto da API gratuita, não uma resposta incorreta demonstrada nos casos concluídos.

As próximas etapas previstas são: unificar o fluxo da interface e do motor de testes, integrar SQLite mantendo os contratos das ferramentas, repetir a avaliação em condições documentadas e preparar a discussão final dos resultados. Esses itens são **planejados**, não funcionalidades já concluídas nesta versão.
