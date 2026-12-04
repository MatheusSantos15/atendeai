# 🤖 AtendeAI — Assistente Inteligente para Atendimento

Projeto acadêmico desenvolvido como parte da disciplina de Inteligência Artificial do curso de Análise e Desenvolvimento de Sistemas.

O **AtendeAI** é um assistente virtual baseado em Large Language Model (LLM), desenvolvido para automatizar consultas e responder dúvidas frequentes de clientes de serviços de delivery, utilizando linguagem natural e integração com ferramentas externas (*Function Calling*).

## 1. Objetivo

Desenvolver e avaliar uma aplicação capaz de interpretar solicitações de clientes, consultar informações de uma pizzaria fictícia e fornecer respostas contextualizadas.

Além da implementação, o projeto busca avaliar a qualidade das respostas, a seleção das ferramentas e o desempenho da aplicação por meio de experimentos reproduzíveis.

## 2. Tecnologias utilizadas

- **Python:** linguagem principal da aplicação.
- **Streamlit:** interface web para interação com o usuário.
- **Groq API:** serviço utilizado para acessar o LLM.
- **GPT-OSS 20B:** modelo de linguagem utilizado nos experimentos iniciais.
- **Function Calling:** mecanismo para integração do LLM com funções Python.
- **CSV:** armazenamento dos casos e resultados dos experimentos.
- **Matplotlib:** geração dos gráficos da avaliação.
- **Git e GitHub:** versionamento e colaboração.

Os dados fictícios da pizzaria são armazenados inicialmente em estruturas Python. A integração com SQLite está prevista como evolução do projeto.

## 3. Funcionalidades implementadas

O assistente disponibiliza três ferramentas principais:

| Ferramenta | Descrição |
|---|---|
| `consultar_pedido` | Consulta status, itens e informações de pedidos |
| `consultar_cardapio` | Consulta produtos, preços e disponibilidade |
| `consultar_info_empresa` | Consulta horários, formas de pagamento e tempo médio de preparo |

O LLM identifica quando uma solicitação exige informações externas e pode solicitar a execução da ferramenta apropriada.

A aplicação também permite conversar diretamente com o assistente, mantendo um histórico durante a sessão.

## 4. Arquitetura

O sistema é composto por:

- **Interface (`app.py`):** interação do usuário com o assistente.
- **Motor de avaliação (`motor.py`):** execução das perguntas com Groq e Function Calling, independentemente do Streamlit.
- **Ferramentas (`tools/`):** funções responsáveis por consultar as informações disponíveis.
- **Dados (`database/`):** informações fictícias de pedidos, cardápio e funcionamento.
- **Testes (`tests/`):** casos de teste, execução automatizada, métricas e gráficos.

Atualmente, a interface e o motor de avaliação possuem fluxos próprios de integração com a Groq. A unificação desses componentes está prevista para uma etapa posterior.

## 5. Instalação e configuração

### Pré-requisitos

- Python instalado.
- Git instalado.
- Uma conta na plataforma Groq.
- Uma chave de API válida da Groq.

### Clonar o repositório

```bash
git clone https://github.com/MatheusSantos15/atendeai.git
cd atendeai
```

### Criar um ambiente virtual

```bash
python -m venv .venv
```

Ativar no PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### Instalar as dependências

```bash
python -m pip install -r requirements.txt
```

### Configurar a chave da Groq

Crie um arquivo `.env` na raiz do projeto:

```dotenv
GROQ_API_KEY=sua_chave_aqui
```

**Atenção:** nunca publique a chave de API. O arquivo `.env` deve permanecer fora do controle de versão.

### Inicialização do banco de dados

O AtendeAI utiliza SQLite para armazenar informações fictícias sobre pedidos, produtos e funcionamento da pizzaria.

Antes de executar a aplicação pela primeira vez, é necessário inicializar o banco de dados.

Com o ambiente virtual ativado, execute na raiz do projeto:

```powershell
python -c "from database.sqlite_db import popular_banco; popular_banco()"
```

Esse comando cria as tabelas necessárias, caso ainda não existam, e importa os registros iniciais definidos em `database/delivery_data.py`.

O banco será armazenado no arquivo `database/atendeai.db`.

**Observações:**

- Não é necessário instalar um servidor de banco de dados, pois o SQLite já está disponível no Python.
- O arquivo `.db` não é enviado ao GitHub, sendo gerado localmente.
- A inicialização precisa ser realizada apenas na primeira execução. A função verifica se os registros iniciais já foram importados.
- A carga inicial não deve ser executada como mecanismo de atualização de dados após a ampliação da base.

Após a inicialização, execute a aplicação:

```powershell
streamlit run app.py
```
### Ampliação dos dados

Após inicializar o banco SQLite com os dados originais, execute:

```powershell
python -m database.ampliar_dados

No arquivo real, mantenha os comandos em blocos Markdown, como fizemos anteriormente.

O procedimento completo para alguém que acabou de clonar o projeto será:

```powershell
python -c "from database.sqlite_db import popular_banco; popular_banco()"

python -m database.ampliar_dados

streamlit run app.py

## 6. Executando a aplicação

Com o ambiente virtual ativado:

```bash
python -m streamlit run app.py
```

O Streamlit normalmente disponibilizará a aplicação em:

`http://localhost:8501`

A interface permitirá enviar perguntas ao assistente e receber respostas contextualizadas.

## 7. Testes e avaliação

O projeto possui um conjunto inicial de 20 casos de teste, incluindo consultas de pedidos, cardápio, informações gerais, mensagens ambíguas e situações fora do escopo.

Para executar a bateria automatizada:

```bash
python -m tests.executar_lote --intervalo 20
```

Para executar apenas dois casos:

```bash
python -m tests.executar_lote --limite 2
```

Os experimentos registram respostas, ferramentas executadas, tempo, consumo de tokens e erros.

As principais métricas utilizadas são:

1. Taxa de respostas corretas.
2. Taxa de seleção correta de ferramentas.
3. Tempo médio de resposta.

Os resultados são armazenados em arquivos CSV, utilizados posteriormente pelos scripts de análise e geração de gráficos.

**Nota:** a utilização da API está sujeita aos limites do plano contratado. Os experimentos iniciais utilizaram o plano gratuito da Groq.

## 8. Limitações e cuidados

- Os dados são fictícios e não representam pedidos reais.
- A qualidade das respostas depende do comportamento do LLM.
- Podem ocorrer falhas na geração e seleção de chamadas de ferramentas.
- A utilização da API está sujeita a limites de requisições e tokens.
- O sistema não possui autenticação de clientes.
- O histórico do chat não é persistido permanentemente.
- A persistência com SQLite ainda não foi implementada.

O assistente deve evitar fornecer informações não presentes na base de dados e reconhecer situações em que não possui dados suficientes.

## 9. Próximas etapas

- Consolidar a documentação experimental.
- Integrar SQLite para persistência das informações fictícias.
- Unificar o fluxo de execução da interface e do motor de avaliação.
- Reexecutar os experimentos e comparar os resultados.
- Consolidar a documentação técnica e a apresentação final.

## 10. Autores

- Matheus Santos do Nascimento
- Matheus de Jesus Francisco

**Licença:** MIT.

## Avaliação experimental

O projeto possui um conjunto de 20 casos de teste para avaliar
a correção das respostas, a seleção de ferramentas e o desempenho.

A metodologia, os resultados e as limitações estão documentados em:

[Relatório de Avaliação Experimental](docs/avaliacao.md)