# FinAI — Agente de Inteligência Financeira (RAG & LLMs)

> 🇺🇸 [English README](README.md)

Assistente conversacional em **Python + Streamlit** integrado à API do **Google Gemini**, utilizando **RAG (Retrieval-Augmented Generation)** sobre uma base de conhecimento local (`base_conhecimento.txt`) para responder dúvidas sobre investimentos brasileiros (Selic, CDB, IPCA, Tesouro Direto) com menor risco de alucinação.

## Arquitetura do Fluxo

```mermaid
flowchart LR
    U[Usuário / Streamlit UI] --> Q[Pergunta em Chat]
    B[(base_conhecimento.txt)] --> P[System Instruction / Contexto RAG]
    Q --> G[Google Gemini API]
    P --> G
    G --> R[Resposta Fundamentada]
    R --> U
```

## Stack

- **Linguagem:** Python 3.10+
- **LLM & Prompting:** Google Gemini (`google-generativeai`) + System Instructions com contexto RAG
- **Interface:** Streamlit (`st.chat_message`, `st.session_state`)

## Estrutura do Projeto

- `app.py` — Aplicação Streamlit, validação de `GEMINI_API_KEY`, carga da base de conhecimento e loop de chat
- `base_conhecimento.txt` — Base textual de referência utilizada como contexto RAG
- `requirements.txt` — Dependências (`streamlit`, `google-generativeai`)
- `.env.example` — Modelo de variável de ambiente necessária

## Como Executar Localmente

```bash
git clone https://github.com/matheusbgoes/FinAI-Agente-de-Inteligencia-Financeira.git
cd FinAI-Agente-de-Inteligencia-Financeira
pip install -r requirements.txt
```

Configure sua chave da Google AI Studio na variável de ambiente `GEMINI_API_KEY` (PowerShell / Bash):

```powershell
$env:GEMINI_API_KEY="sua_chave_aqui"
streamlit run app.py
```
