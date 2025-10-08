# 🤖 Agente Autônomo para Análise de Dados em CSV

Este projeto implementa um agente autônomo capaz de analisar arquivos de dados no formato CSV. Utilizando um modelo de linguagem avançado (LLM), o agente pode interpretar perguntas do usuário, realizar análises complexas, gerar visualizações de dados e responder em linguagem natural.

A interface foi desenvolvida com Streamlit, permitindo que o usuário faça o upload de seu arquivo CSV, insira suas credenciais de API e interaja com o agente através de um chat em tempo real.

## Framework e Arquitetura

O núcleo deste projeto é construído sobre o framework **LangChain**, que facilita a orquestração de agentes autônomos, o gerenciamento de ferramentas e a manutenção de memória conversacional.

### Framework de Orquestração: LangChain

A escolha do LangChain se deu por sua flexibilidade e poder para criar aplicações baseadas em LLMs. A implementação utiliza os seguintes componentes principais:

-   **Agente ReAct (`create_react_agent`)**: O agente é baseado no paradigma *Reasoning and Acting* (Raciocinar e Agir). Ele não apenas responde diretamente, mas é capaz de "pensar" passo a passo, escolher a ferramenta mais adequada para a tarefa, executar a ação e observar o resultado antes de formular a resposta final.
-   **Ferramentas (`Tools`)**: O agente foi equipado com a `PythonAstREPLTool`, uma ferramenta poderosa que lhe dá a capacidade de escrever e executar código Python. Isso permite que ele utilize bibliotecas como `Pandas` para manipulação e análise de dados e `Matplotlib` para a criação de gráficos.
-   **Memória (`ConversationSummaryBufferMemory`)**: Para manter o contexto durante a conversa, o agente utiliza uma memória que armazena e resume o histórico do chat. Isso permite que ele se lembre de perguntas e respostas anteriores para responder a novas perguntas de forma mais precisa.
-   **Executor (`AgentExecutor`)**: Este é o componente que "dá vida" ao agente, gerenciando o ciclo de raciocínio-ação, executando as ferramentas escolhidas e lidando com o fluxo de informações entre o LLM, as ferramentas e a memória.

### Estrutura do Projeto

O código é modular e está organizado da seguinte forma para separar as responsabilidades:

-   `interface_main.py`:
    -   Responsável por toda a interface do usuário, criada com **Streamlit**.
    -   Gerencia o upload do arquivo CSV, a entrada da chave de API e a exibição do chat.
    -   Captura as perguntas do usuário e as envia para o backend.

-   `agent_backend.py`:
    -   Contém a lógica principal para a criação e configuração do agente LangChain.
    -   Define as ferramentas, o prompt (instruções do agente), a memória e o modelo de linguagem (OpenAI GPT-4o).
    -   Encapsula a lógica de invocação do agente em funções que são chamadas pela interface.

-   `data/`:
    -   Diretório destinado a armazenar os conjuntos de dados. O projeto inclui o `creditcard.csv` como exemplo.

-   `pyproject.toml`:
    -   Arquivo de configuração do projeto, que define suas dependências, como `langchain`, `streamlit`, `pandas` e `matplotlib`.

## Como Executar

1.  **Pré-requisitos**:
    -   Python 3.10+
    -   Gerenciador de pacotes `uv` (ou `pip`).

2.  **Instalação**:
    -   Clone o repositório.
    -   Instale as dependências a partir do `pyproject.toml`:
        ```bash
        uv pip install -r requirements.txt 
        # ou pip install -r requirements.txt
        ```

3.  **Execução**:
    -   Execute a aplicação Streamlit através do terminal:
        ```bash
        streamlit run interface_main.py
        ```
    -   Abra o navegador no endereço fornecido (geralmente `http://localhost:8501`).
    -   Na barra lateral, insira sua chave de API da OpenAI e faça o upload de um arquivo CSV.
    -   Clique em "Iniciar Agente" e comece a conversar com seus dados!
