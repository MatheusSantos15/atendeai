
import os

import streamlit as st
from dotenv import load_dotenv
from groq import RateLimitError, APIError

from motor import executar_pergunta


# Carregar variáveis de ambiente
load_dotenv()

# Configuração da interface
st.set_page_config(
    page_title="AtendeAI",
    page_icon="🤖",
)

st.title("AtendeAI 🤖")
st.caption("Assistente inteligente para atendimento de delivery")

# Carregar a chave da API
api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    st.error("Configure a GROQ_API_KEY no arquivo .env")
    st.stop()

# Inicializar histórico da conversa
if "mensagens" not in st.session_state:
    st.session_state.mensagens = []

# Botão para limpar conversa
if st.button("Limpar Conversa"):
    st.session_state.mensagens = []
    st.rerun()

# Exibir histórico na interface
for mensagem in st.session_state.mensagens:
    with st.chat_message(mensagem["role"]):
        st.markdown(mensagem["content"])

# Campo de entrada do usuário
pergunta = st.chat_input("Como posso ajudar?")

if pergunta:
    # Adicionar pergunta ao histórico
    st.session_state.mensagens.append({
        "role": "user",
        "content": pergunta,
    })

    with st.chat_message("user"):
        st.markdown(pergunta)

    with st.chat_message("assistant"):
        try:
            # Recuperar até 5 mensagens anteriores à pergunta atual
            mensagens_anteriores = st.session_state.mensagens[:-1][-5:]

            # Executar o processamento no motor
            resultado = executar_pergunta(
                pergunta,
                api_key,
                historico=mensagens_anteriores
            )

            resposta = resultado["resposta"]

            # Exibir a resposta do assistente
            st.markdown(resposta)

            # Salvar a resposta no histórico
            st.session_state.mensagens.append({
                "role": "assistant",
                "content": resposta,
            })

            # Exibir métricas da execução
            if resultado["tokens"]:
                st.caption(
                    f"Tokens: {resultado['tokens']} | "
                    f"Tempo: {resultado['tempo_segundos']:.2f}s"
                )

        except RateLimitError as e:
            st.warning(f"Limite de utilização da Groq atingido: {e}")

        except APIError as e:
            st.error(f"Erro na API da Groq: {e}")

        except ValueError as e:
            st.error(f"Resposta inválida: {e}")
