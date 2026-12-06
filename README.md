# 🤖 AtendeAI — Assistente Inteligente para Atendimento

Projeto acadêmico desenvolvido como parte da disciplina de Inteligência Artificial do curso de Análise e Desenvolvimento de Sistemas.

O **AtendeAI** é um assistente virtual baseado em *Large Language Model* (LLM), desenvolvido para responder dúvidas frequentes de clientes de serviços de delivery por meio de linguagem natural, **Function Calling** e integração com banco de dados SQLite.

O protótipo utiliza uma pizzaria fictícia como cenário de aplicação e inclui uma estrutura de avaliação experimental para analisar a qualidade das respostas, a seleção de ferramentas e o desempenho do sistema.

## 1. Objetivo

Desenvolver e avaliar uma aplicação capaz de interpretar solicitações de clientes, consultar informações de uma pizzaria e fornecer respostas contextualizadas utilizando um modelo de linguagem.

Além da implementação, o projeto busca demonstrar a importância de um processo de avaliação contínua, por meio de testes automatizados, métricas quantitativas e análise crítica das respostas produzidas.

## 2. Tecnologias utilizadas

- **Python:** linguagem principal da aplicação.
- **Streamlit:** interface web para interação com o usuário.
- **Groq API:** serviço de acesso ao modelo de linguagem.
- **GPT-OSS 20B (`openai/gpt-oss-20b`):** modelo utilizado no projeto.
- **Function Calling:** mecanismo que permite ao LLM solicitar a execução de ferramentas Python.
- **SQLite:** banco de dados relacional para armazenamento das informações fictícias.
- **CSV:** armazenamento dos casos de teste e resultados experimentais.
- **Matplotlib:** geração de gráficos de avaliação.
- **Git e GitHub:** versionamento e colaboração.

## 3. Funcionalidades implementadas

O AtendeAI permite que o usuário consulte informações da pizzaria utilizando linguagem natural.

O assistente possui três ferramentas principais:

| Ferramenta | Descrição |
|---|---|
| `consultar_pedido` | Consulta status, itens, valores e previsões de entrega de pedidos |
| `consultar_cardapio` | Consulta produtos, preços, categorias e disponibilidade |
| `consultar_info_empresa` | Consulta horários, pagamentos, entregas, retirada e políticas de atendimento |

O modelo interpreta a solicitação e, quando necessário, seleciona uma ferramenta para recuperar informações cadastradas.

Também foram implementados:

- Interface de chat com histórico durante a sessão.
- Botão para limpar a conversa.
- Persistência dos dados fictícios utilizando SQLite.
- Tratamento de determinadas variações de pesquisa e erros ortográficos.
- Registro de chamadas de ferramentas, tempos e consumo de tokens.
- Execução automatizada de casos de teste.
- Análise de métricas e geração de gráficos.

O sistema possui caráter consultivo. Não executa operações comerciais, como criar, modificar ou cancelar pedidos.

## 4. Arquitetura

A aplicação utiliza uma arquitetura modular, separando interface, processamento, ferramentas e persistência.

**Componentes principais:**

- **`app.py`:** interface Streamlit e gerenciamento do histórico da conversa.
- **`motor.py`:** comunicação com a Groq API, prompt do sistema, Function Calling e coleta de métricas.
- **`tools/`:** funções responsáveis pela consulta de pedidos, cardápio e informações da pizzaria.
- **`database/`:** estrutura SQLite, dados iniciais, consultas e scripts de ampliação da base.
- **`tests/`:** casos de teste, execução automatizada, avaliação de resultados e geração de gráficos.
- **`docs/`:** documentação técnica e experimental.

O `motor.py` é compartilhado pela aplicação Streamlit e pelos testes automatizados, evitando a duplicação da lógica principal de comunicação com o LLM.

O fluxo de processamento pode ser resumido em:

1. O usuário envia uma pergunta pela interface.
2. O motor encaminha a solicitação ao LLM.
3. O modelo identifica se é necessário utilizar uma ferramenta.
4. A ferramenta consulta os dados disponíveis no SQLite.
5. O resultado da consulta é enviado ao modelo.
6. O modelo produz a resposta final, apresentada ao usuário.

Nos experimentos automatizados, as perguntas são executadas individualmente, sem histórico de conversa anterior.

## 5. Instalação e configuração

### Pré-requisitos

- Python 3.11.
- Git.
- Conta na plataforma Groq.
- Chave de API válida da Groq.

### Clonar o repositório

```bash
git clone https://github.com/MatheusSantos15/atendeai.git
cd atendeai
```

### Criar o ambiente virtual

```powershell
python -m venv .venv
```

Ativar no PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### Instalar as dependências

```powershell
python -m pip install -r requirements.txt
```

### Configurar a chave da API

Crie um arquivo `.env` na raiz do projeto:

```dotenv
GROQ_API_KEY=sua_chave_aqui
```

**Atenção:** a chave é uma informação sensível. O arquivo `.env` não deve ser publicado no GitHub.

### Inicializar o banco de dados

O AtendeAI utiliza SQLite para armazenar informações fictícias sobre pedidos, produtos e funcionamento da pizzaria.

Na primeira execução, inicialize o banco:

```powershell
python -c "from database.sqlite_db import popular_banco; popular_banco()"
```

O comando cria as tabelas necessárias e importa os registros iniciais definidos em `database/delivery_data.py`.

### Ampliar os dados fictícios

Após a inicialização, execute:

```powershell
python -m database.ampliar_dados
```

Esse procedimento acrescenta registros de produtos, pedidos e informações comerciais utilizados nos cenários adicionais de avaliação.

O banco é armazenado em `database/atendeai.db`.

**Observações:**

- O SQLite não exige a instalação de um servidor de banco de dados.
- O arquivo `.db` é gerado localmente e não é versionado no GitHub.
- Os scripts de inicialização e ampliação permitem reconstruir a base fictícia necessária para executar o protótipo.

## 6. Executando a aplicação

Com o ambiente virtual ativado, a chave configurada e o banco inicializado, execute:

```powershell
python -m streamlit run app.py
```

O Streamlit normalmente disponibiliza a aplicação em:

`http://localhost:8501`

A interface permite realizar perguntas e consultar informações da pizzaria.

**Exemplos de perguntas:**

- Qual é o status do pedido 1001?
- Quanto custa a Pizza Calabresa?
- Vocês aceitam Pix?
- Qual é o horário de funcionamento?
- Vocês entregam no Jaraguá?
- Posso cancelar um pedido que já está em preparo?

As respostas são geradas com base nas informações disponíveis nas ferramentas e no banco de dados.

## 7. Testes e avaliação experimental

O projeto possui **30 casos de teste**, abrangendo:

- Consultas a pedidos existentes e inexistentes.
- Preços, produtos e disponibilidade.
- Horários, pagamentos e informações comerciais.
- Políticas de retirada, entrega e cancelamento.
- Perguntas ambíguas ou incompletas.
- Solicitações fora do escopo.
- Erros ortográficos e recomendações de produtos.

Os casos estão cadastrados em:

`tests/casos_teste.csv`

### Executar os testes

Para conferir os casos cadastrados:

```powershell
python -m tests.executar_testes
```

Para executar os 30 testes com intervalo de 30 segundos:

```powershell
python -m tests.executar_lote --limite 30 --intervalo 30
```

Para executar apenas casos específicos:

```powershell
python -m tests.executar_lote --ids 1 24 28 --intervalo 30
```

O executor gera arquivos CSV contendo respostas, ferramentas utilizadas, tempos, tokens, status de execução e campos destinados à avaliação.

O intervalo configurado busca reduzir a pressão sobre os limites da API, mas não garante a ausência de erros de requisição.

### Resultados da avaliação final

A avaliação final foi realizada em **6 de dezembro de 2026**, com os 30 casos executados em uma única rodada.

| Indicador | Resultado |
|---|---:|
| Testes executados | 30 |
| Taxa de conclusão | **100%** |
| Seleção correta de ferramentas | **100%** |
| Taxa de respostas corretas | **93,33%** |
| Tempo médio de resposta | **0,70 s** |
| Tokens médios por execução | 1.770,17 |
| Tokens totais registrados | 53.105 |

A qualidade das respostas foi verificada manualmente, considerando os critérios de aceitação. As métricas de execução foram coletadas automaticamente.

Os resultados representam o desempenho observado nos casos testados, não uma garantia de desempenho em situações reais.

**Arquivo da rodada final:**

`tests/resultados/rodada_20261206_150420_074210.csv`

**Arquivo com avaliação manual:**

`tests/resultados/avaliacao_final_30_testes.csv`

### Calcular métricas e gerar gráficos

Utilizando o CSV com as classificações manuais:

```powershell
python -m tests.analisar_resultados tests/resultados/avaliacao_final_30_testes.csv
```

Para gerar os gráficos:

```powershell
python -m tests.gerar_graficos tests/resultados/avaliacao_final_30_testes.csv
```

Os gráficos são armazenados em `tests/resultados/graficos/`.

A metodologia detalhada, os experimentos anteriores e a discussão dos resultados estão documentados em:

**[Relatório de Avaliação Experimental](docs/avaliacao.md)**

## 8. Limitações e análise crítica

Embora o protótipo tenha apresentado resultados positivos, a avaliação identificou limitações relevantes.

**Interpretação de perguntas ambíguas**

No teste 18, o assistente presumiu que uma solicitação sem contexto estava relacionada a um pedido e solicitou seu número, em vez de pedir esclarecimento de forma neutra.

**Recuperação de informações**

No teste 25, o assistente selecionou corretamente a ferramenta de consulta ao cardápio, mas não identificou a água mineral cadastrada como indisponível. Uma consulta direta à função de busca também retornou uma lista vazia.

Esses resultados demonstram que **a seleção correta de ferramentas não garante, isoladamente, a qualidade da resposta final**.

Outras limitações incluem:

- Dependência da disponibilidade e dos limites da Groq API.
- Variabilidade das respostas geradas pelo LLM.
- Utilização de dados fictícios.
- Ausência de autenticação e integração comercial real.
- Histórico de conversa limitado à sessão da aplicação.
- Quantidade limitada de cenários experimentais.
- Avaliação manual e binária da qualidade das respostas.

O protótipo foi desenvolvido para fins acadêmicos e não deve ser interpretado como um sistema de atendimento comercial pronto para produção.

## 9. Possíveis melhorias futuras

As principais possibilidades de evolução incluem:

- Aprimorar a recuperação de produtos e o tratamento de nomes alternativos.
- Melhorar a interpretação de mensagens ambíguas.
- Ampliar os testes para conversas com múltiplas interações.
- Repetir os experimentos para avaliar a consistência das respostas.
- Adicionar mecanismos de autenticação e funcionalidades comerciais, caso o sistema evolua para um contexto real.
- Incorporar novas métricas para avaliar a qualidade das respostas.

A avaliação contínua é parte essencial da evolução de sistemas baseados em modelos de linguagem.

## 10. Autores

- Matheus Santos do Nascimento
- Matheus de Jesus Francisco

**Licença:** MIT.