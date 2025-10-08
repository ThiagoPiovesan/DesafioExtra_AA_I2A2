import os
import pandas as pd
import streamlit as st

from langchain.schema import HumanMessage
from agent_backend import create_agent, get_agent_response

def main():
    """
    Configura e exibe a interface principal para a ferramenta de análise de CSV.
    """
    st.set_page_config(
        page_title="Agente de Análise de CSV",
        page_icon="🤖",
        layout="wide",
    )

    st.title("🤖 Agente Autônomo para Análise de CSV")

    # --- Inicialização do Estado da Sessão ---
    if "chat_display" not in st.session_state:   # para mostrar no streamlit
        st.session_state.chat_display = []
    if "chat_history" not in st.session_state:   # para memória do LangChain
        st.session_state.chat_history = []
    if "agent_executor" not in st.session_state:
        st.session_state.agent_executor = None

    # --- Configurações na Barra Lateral ---
    with st.sidebar:
        st.header("⚙️ Configurações")

        llm_provider = st.selectbox(
            "Escolha o Provedor de LLM:",
            ["OpenAI"], # Por enquanto, apenas OpenAI
            help="Selecione o serviço de modelo de linguagem."
        )

        api_key = st.text_input(
            "Digite sua Chave de API:",
            type="password",
            help=f"Insira sua chave de API para o {llm_provider}."
        )

        st.header("📤 Upload do Arquivo")
        uploaded_file = st.file_uploader(
            "Selecione um arquivo CSV",
            type=["csv"]
        )

        # Botão para inicializar o agente
        if st.button("Iniciar Agente"):
            if uploaded_file and api_key:
                with st.spinner("Carregando dados e inicializando o agente..."):
                    try:
                        df = pd.read_csv(uploaded_file)
                        st.session_state.agent_executor = create_agent(api_key, llm_provider, df)
                        st.session_state.chat_display = []  # limpa histórico de exibição
                        st.session_state.chat_history = []  # limpa histórico do agente
                        st.success("Agente pronto! Você já pode fazer suas perguntas.")
                    except Exception as e:
                        st.error(f"Erro ao inicializar o agente: {e}")
            else:
                st.warning("Por favor, forneça a API Key e faça o upload de um arquivo CSV.")

    # --- Área Principal do Chat ---
    st.header("💬 Converse com seus Dados")

    # Exibe o histórico do chat
    for sender, message in st.session_state.chat_display:
        with st.chat_message(sender):
            st.write(message)
            if sender == "Agente" and os.path.exists("temp_chart.png"):
                st.image("temp_chart.png")
                os.remove("temp_chart.png")  # remove o arquivo após exibir

    # Input do usuário
    user_question = st.chat_input("Faça uma pergunta sobre o seu arquivo CSV...")

    if user_question:
        if st.session_state.agent_executor:
            # Histórico para exibição
            st.session_state.chat_display.append(("Usuário", user_question))
            with st.chat_message("Usuário"):
                st.write(user_question)

            # Histórico para o agente
            st.session_state.chat_history.append(HumanMessage(content=user_question))

            # Processa a pergunta com o agente
            with st.spinner("Analisando..."):
                response = get_agent_response(
                    st.session_state.agent_executor,
                    user_question,
                    st.session_state.chat_history
                )
                agent_response = response.get("output", "Não consegui processar a resposta.")

                # Exibe resposta
                st.session_state.chat_display.append(("Agente", agent_response))
                with st.chat_message("Agente"):
                    st.write(agent_response)
                    if os.path.exists("temp_chart.png"):
                        st.image("temp_chart.png")
                        os.remove("temp_chart.png")
        else:
            st.warning("Por favor, inicie o agente na barra lateral primeiro.")

if __name__ == "__main__":
    main()
