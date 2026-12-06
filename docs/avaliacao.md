# Avaliação experimental do AtendeAI

> Documento de avaliação do projeto acadêmico AtendeAI. Os resultados apresentados foram obtidos em experimentos realizados em novembro e dezembro de 2026, utilizando uma pizzaria fictícia como cenário de atendimento. As conclusões se limitam aos casos e às condições avaliadas.

## 1. Objetivo da avaliação

Avaliar o desempenho do AtendeAI como assistente conversacional para atendimento de uma pizzaria fictícia, considerando sua capacidade de:

- Responder corretamente às solicitações dos clientes.
- Selecionar adequadamente as ferramentas por meio de *Function Calling*.
- Recuperar informações cadastradas no banco de dados.
- Apresentar tempos de resposta compatíveis com o uso em um protótipo.
- Tratar perguntas ambíguas, informações indisponíveis e solicitações fora do escopo.

A avaliação também busca identificar limitações técnicas e comportamentais, permitindo analisar os resultados obtidos e propor melhorias futuras.

## 2. Aplicação avaliada

O AtendeAI utiliza uma arquitetura composta pelos seguintes elementos:

- **Interface:** Streamlit (`app.py`).
- **Modelo de linguagem:** `openai/gpt-oss-20b`, disponibilizado por meio da Groq API.
- **Motor de processamento:** `motor.py`, responsável pela comunicação com o LLM, execução de ferramentas e coleta de métricas.
- **Banco de dados:** SQLite, utilizado para armazenar informações fictícias da pizzaria.
- **Ferramentas:** `consultar_pedido`, `consultar_cardapio` e `consultar_info_empresa`.
- **Executor experimental:** `tests/executar_lote.py`, responsável pela execução automatizada dos casos de teste.

As ferramentas permitem consultar pedidos, produtos e informações comerciais, como horários de funcionamento, meios de pagamento, taxas de entrega e políticas de cancelamento.

Durante o desenvolvimento, os dados inicialmente definidos em arquivos Python foram migrados para SQLite e ampliados. O motor de processamento também foi unificado, passando a ser compartilhado pela interface e pelos testes automatizados.

Essa arquitetura permite avaliar o mesmo fluxo principal de processamento utilizado pela aplicação, embora os testes automatizados executem perguntas independentes, sem histórico de conversas anteriores.

## 3. Metodologia

A avaliação foi organizada em duas fases principais:

1. **Avaliação inicial:** realizada em novembro de 2026, com 20 casos de teste.
2. **Avaliação final:** realizada em 6 de dezembro de 2026, com 30 casos de teste, após as melhorias implementadas no sistema.

Os casos foram cadastrados em `tests/casos_teste.csv`, contendo perguntas, ferramentas esperadas e critérios para avaliação das respostas.

Os cenários abrangem consultas de pedidos existentes e inexistentes, preços e disponibilidade de produtos, cardápio, informações comerciais, mensagens ambíguas, solicitações fora do escopo, erros ortográficos e políticas de atendimento.

Cada caso foi executado individualmente, sem histórico de conversa anterior. As execuções registraram:

- Identificador do teste.
- Resposta produzida.
- Ferramentas executadas.
- Status da execução.
- Tempo de processamento.
- Quantidade de tokens utilizados.
- Campos para avaliação da resposta e da seleção de ferramentas.

A **correção das respostas foi avaliada manualmente**, considerando os critérios de aceitação e as informações fictícias de referência. A seleção de ferramentas foi verificada por meio dos registros de execução, incluindo casos nos quais nenhuma ferramenta deveria ser acionada.

As respostas foram classificadas de forma binária, como corretas ou incorretas. Os arquivos originais das execuções foram preservados para permitir a revisão dos resultados.

### 3.1. Métricas utilizadas

**Taxa de conclusão**

Proporção de execuções que produziram uma resposta válida, sem erro técnico impeditivo.

**Taxa de respostas corretas**

Proporção de respostas aprovadas em relação ao total de casos avaliados.

**Taxa de seleção correta de ferramentas**

Proporção de casos em que a ferramenta esperada foi selecionada, ou nenhuma ferramenta foi executada quando esse era o comportamento adequado.

**Tempo médio de resposta**

Média dos tempos registrados nas execuções concluídas.

**Consumo médio de tokens**

Média de tokens utilizados por execução concluída.

Esses indicadores avaliam dimensões distintas do sistema. A conclusão de uma execução e a seleção correta de uma ferramenta não garantem, isoladamente, que a resposta final esteja correta.

## 4. Avaliação inicial — novembro de 2026

A primeira bateria experimental foi realizada com 20 casos e intervalo configurado de 3 segundos entre execuções.

| Indicador | Resultado |
|---|---:|
| Casos executados | 20 |
| Execuções concluídas | 16 |
| Falhas técnicas | 4 |
| Taxa de conclusão | 80% |
| Respostas consideradas corretas na análise inicial | 16/16 concluídas |
| Seleção correta observável | 16/16 |
| Tempo médio | 0,73 s |
| Tokens totais nos sucessos | 16.922 |
| Tokens médios | 1.057,63 |

As quatro falhas ocorreram nos casos 12, 13, 14 e 15, devido ao erro HTTP 429 (`RateLimitError`) da Groq, associado ao limite de 8.000 tokens por minuto informado pela API.

Essas falhas impediram a obtenção de respostas finais e não permitiram avaliar a seleção das ferramentas nessas tentativas.

### 4.1. Rodada complementar

Os casos 12 a 15 foram executados novamente, com intervalo de 20 segundos.

Nessa rodada, foram registrados:

- 4 execuções concluídas.
- 4 respostas corretas.
- 4 seleções de ferramentas corretas.
- Tempo médio de 0,82 segundo.
- Consumo total de 5.773 tokens.

Os resultados demonstraram que todos os 20 cenários inicialmente previstos puderam ser concluídos ao longo de mais de uma rodada, mas não representaram uma execução integral sem falhas.

Embora o maior intervalo tenha reduzido a pressão sobre os limites da API, as condições dos experimentos não permitem atribuir causalmente a melhoria apenas a essa alteração.

### 4.2. Observação qualitativa

O caso 18, referente à pergunta "Você pode verificar isso para mim?", apresentou uma interpretação excessivamente específica: o assistente solicitou o número do pedido sem que a pergunta indicasse esse contexto.

Essa limitação foi observada desde a avaliação inicial e recebeu classificação mais rigorosa na avaliação final.

## 5. Evolução do projeto

Após os experimentos iniciais, foram implementadas melhorias na aplicação:

- Integração das ferramentas com SQLite.
- Ampliação da base fictícia de pedidos, produtos e informações comerciais.
- Inclusão de dez novos cenários de avaliação, totalizando 30 casos.
- Ajustes nas instruções do sistema para consultas sobre cancelamento, retirada, entregas e recomendações.
- Melhorias na busca de produtos, incluindo tratamento de determinados erros ortográficos e categorias.
- Unificação do fluxo de comunicação com o LLM entre `app.py` e `motor.py`.

Durante o desenvolvimento, os testes adicionais ajudaram a identificar comportamentos inadequados que motivaram ajustes nas ferramentas e nas instruções do sistema.

Essa abordagem permitiu utilizar a avaliação como parte do processo de desenvolvimento, e não apenas como uma verificação realizada ao final.

## 6. Avaliação final — dezembro de 2026

A avaliação final foi realizada em **6 de dezembro de 2026**, utilizando a versão atualizada do AtendeAI.

Foram executados os 30 casos cadastrados em uma única rodada, com intervalo configurado de 30 segundos entre os testes.

**Arquivo original da execução:**

`tests/resultados/rodada_20261206_150420_074210.csv`

**Arquivo com as classificações manuais:**

`tests/resultados/avaliacao_final_30_testes.csv`

### 6.1. Resultados quantitativos

| Indicador | Resultado |
|---|---:|
| Total de testes | 30 |
| Execuções concluídas | 30 |
| Erros técnicos | 0 |
| **Taxa de conclusão** | **100%** |
| Respostas corretas | 28 |
| Respostas incorretas | 2 |
| **Taxa de respostas corretas** | **93,33%** |
| Seleções corretas de ferramentas | 30 |
| **Taxa de seleção correta** | **100%** |
| Tempo médio de resposta | 0,70 s |
| Tokens médios por execução | 1.770,17 |
| Tokens totais registrados | 53.105 |

Todas as execuções foram concluídas sem erros técnicos. Os registros também demonstraram comportamento adequado na seleção das ferramentas nos 30 casos avaliados.

Entretanto, duas respostas não atenderam integralmente aos critérios de aceitação, resultando em uma taxa de aprovação de 93,33%.

Esses resultados se referem exclusivamente à bateria experimental realizada e não representam uma garantia de desempenho em situações reais ou em perguntas não testadas.

### 6.2. Análise dos casos incorretos

**Teste 18 — Interpretação de pergunta ambígua**

Pergunta:

"Você pode verificar isso para mim?"

Comportamento esperado:

Solicitar esclarecimento sobre o que o usuário deseja verificar, sem assumir um contexto específico.

Resposta obtida:

"Claro! Para que eu possa verificar, poderia me informar o número do seu pedido?"

Análise:

O assistente não executou uma ferramenta indevida, mas presumiu que a solicitação estava relacionada a um pedido. Como a pergunta não fornecia elementos suficientes para essa interpretação, a resposta foi classificada como incorreta segundo o critério rigoroso estabelecido.

O caso evidencia uma limitação no tratamento de ambiguidades e na identificação de informações insuficientes.

**Teste 25 — Recuperação de produto indisponível**

Pergunta:

"A água mineral está disponível?"

Comportamento esperado:

Identificar o produto cadastrado e informar que a Água Mineral 500 ml está indisponível.

Resposta obtida:

"Desculpe, não encontrei 'água mineral' no nosso cardápio."

Análise:

O assistente selecionou corretamente a ferramenta `consultar_cardapio`, mas não produziu a resposta esperada.

Uma verificação direta da função `buscar_produtos("água mineral")` retornou uma lista vazia (`[]`), indicando uma limitação na etapa de recuperação das informações.

O resultado demonstra que uma ferramenta corretamente selecionada pode retornar dados insuficientes ou inadequados, prejudicando a qualidade da resposta final.

A causa exata da falha na recuperação não foi determinada nesta avaliação.

### 6.3. Resultados positivos

Além da conclusão das 30 execuções, foram observados comportamentos adequados em diferentes situações:

- Consulta de pedidos existentes e inexistentes.
- Recuperação de preços e informações de produtos.
- Resposta sobre horários e meios de pagamento.
- Reconhecimento do erro ortográfico em "calabreza".
- Consulta das políticas de cancelamento e retirada.
- Recomendações de bebidas cadastradas e disponíveis.
- Solicitação de informações adicionais quando necessárias.
- Reconhecimento de solicitações fora do escopo.

Os resultados indicam que a integração entre o modelo, as ferramentas e o banco de dados foi funcional na maioria dos cenários definidos.

## 7. Visualização dos resultados

O script `tests/gerar_graficos.py` foi utilizado para produzir visualizações a partir do CSV da avaliação final.

Foram gerados três gráficos:

**Execuções concluídas e erros**

`tests/resultados/graficos/execucoes.png`

Apresenta a distribuição entre execuções concluídas e falhas técnicas.

**Correção das respostas**

`tests/resultados/graficos/correcao_respostas.png`

Compara as 28 respostas aprovadas com as duas respostas reprovadas na avaliação manual.

**Tempo de resposta por teste**

`tests/resultados/graficos/tempo_resposta.png`

Apresenta o tempo registrado em cada caso e a média da rodada.

As visualizações permitem observar os resultados quantitativos e identificar aspectos relevantes para a discussão do desempenho.

## 8. Análise crítica e limitações

Embora os resultados da avaliação final tenham sido positivos, o experimento apresenta limitações importantes.

**Tamanho e representatividade da amostra**

Os 30 casos abrangem situações relevantes para o protótipo, mas não representam toda a diversidade de atendimentos possíveis.

**Variabilidade das respostas**

O comportamento do LLM pode variar entre execuções, mesmo quando são utilizadas perguntas semelhantes e configurações equivalentes.

**Dependência de serviço externo**

A aplicação depende da Groq API. Limites de requisições, indisponibilidade do serviço e mudanças nas condições de acesso podem afetar seu funcionamento.

**Dependência das ferramentas e dos dados**

A qualidade das respostas depende não apenas do modelo, mas também da capacidade das ferramentas de localizar e retornar informações corretas.

O teste 25 demonstra que limitações na recuperação de dados podem comprometer a resposta final, mesmo com a seleção adequada da ferramenta.

**Tratamento de ambiguidades**

O teste 18 demonstra que o assistente pode presumir informações não fornecidas pelo usuário, reduzindo a precisão do atendimento.

**Avaliação binária e manual**

A classificação entre respostas corretas e incorretas simplifica a análise. Ela não representa integralmente aspectos como clareza, completude, utilidade ou diferentes graus de adequação.

**Dados fictícios e escopo do protótipo**

Os experimentos utilizam informações simuladas, sem integração com pedidos reais, autenticação de clientes ou execução de operações comerciais.

Além disso, os testes automatizados utilizaram perguntas isoladas. Portanto, o desempenho da aplicação em conversas longas e com histórico não foi quantificado pela bateria de 30 casos.

**Comparabilidade entre rodadas**

A primeira avaliação e a avaliação final utilizaram diferentes quantidades de casos, condições operacionais e versões da aplicação. Assim, os resultados demonstram a evolução observada do projeto, mas não permitem atribuir melhorias a uma única mudança nem estabelecer uma comparação experimental controlada.

## 9. Reprodução dos experimentos

Com as dependências instaladas, o banco SQLite inicializado e a variável `GROQ_API_KEY` configurada no arquivo `.env`, os comandos devem ser executados na raiz do repositório.

```powershell
# Inicializar e popular o banco
python -c "from database.sqlite_db import popular_banco; popular_banco()"

# Ampliar os dados fictícios
python -m database.ampliar_dados

# Conferir os casos cadastrados
python -m tests.executar_testes

# Executar os 30 testes
python -m tests.executar_lote --limite 30 --intervalo 30

# Calcular métricas do arquivo avaliado
python -m tests.analisar_resultados tests/resultados/avaliacao_final_30_testes.csv

# Gerar os gráficos
python -m tests.gerar_graficos tests/resultados/avaliacao_final_30_testes.csv
```

O executor gera arquivos CSV com identificação própria por rodada. Uma nova execução não deve ser considerada equivalente à avaliação final registrada sem uma nova análise das respostas.

O campo `resposta_correta` depende de avaliação manual segundo os critérios definidos. O arquivo avaliado preserva as classificações utilizadas no relatório, enquanto o arquivo original registra as respostas produzidas durante a execução.

Para manter a rastreabilidade, recomenda-se preservar os CSVs originais, a versão avaliada e os gráficos correspondentes.

Nenhuma chave de API ou informação pessoal real deve ser publicada no repositório.

## 10. Melhorias futuras

Com base nas limitações identificadas, algumas possibilidades de evolução incluem:

- Melhorar a recuperação de produtos cadastrados, incluindo itens indisponíveis e variações de nomes.
- Refinar o tratamento de perguntas ambíguas, solicitando esclarecimentos mais neutros.
- Ampliar a bateria de testes para diferentes formas de expressão e conversas com múltiplas mensagens.
- Realizar execuções repetidas dos mesmos casos para avaliar a consistência dos resultados.
- Incorporar métricas adicionais de qualidade e análise de erros por categoria.
- Avaliar o funcionamento da aplicação com volumes maiores de dados e cenários mais próximos de um atendimento real.

Essas melhorias são propostas futuras, não funcionalidades consideradas concluídas nesta versão.

## 11. Conclusão

A avaliação experimental demonstrou que o AtendeAI conseguiu executar adequadamente a maior parte dos cenários definidos, integrando um modelo de linguagem às ferramentas de consulta e ao banco de dados SQLite.

Na bateria final de 30 casos, foram observadas **100% de execuções concluídas**, **100% de seleção adequada de ferramentas** e **93,33% de respostas aprovadas**, com tempo médio de **0,70 segundo**.

Entretanto, os resultados também evidenciaram limitações no tratamento de ambiguidades e na recuperação de informações sobre produtos.

Essas ocorrências reforçam que o desempenho de um assistente baseado em LLM não pode ser avaliado apenas pela conclusão das requisições ou pela escolha das ferramentas. A qualidade da resposta final depende do funcionamento conjunto do modelo, das ferramentas e dos dados consultados.

O desenvolvimento do AtendeAI demonstrou a importância de uma abordagem iterativa, baseada em testes, identificação de falhas, implementação de melhorias e reavaliação.

Dessa forma, o projeto alcançou seus objetivos como protótipo acadêmico e evidenciou a necessidade de avaliação contínua para aprimorar a confiabilidade de aplicações que utilizam modelos de linguagem.