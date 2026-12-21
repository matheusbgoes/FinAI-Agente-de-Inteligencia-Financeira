# FinAI — Financial Intelligence Agent (RAG & LLMs)

[![Live App](https://img.shields.io/badge/Live_Demo-Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://finai-matheusgoes.streamlit.app/)

> 🇧🇷 [Ler versão em Português (README.pt-br.md)](README.pt-br.md)

Conversational AI assistant built with **Python + Streamlit** and integrated with the **Google Gemini API**, applying **RAG (Retrieval-Augmented Generation)** over a local knowledge base (`base_conhecimento.txt`) to answer financial and fixed-income education questions (Selic, CDB, IPCA, Brazilian Treasury bonds) with prompt guardrails and reduced hallucination risk.

## Architecture Flow

```mermaid
flowchart LR
    U[User / Streamlit UI] --> Q[Chat Prompt]
    B[(base_conhecimento.txt)] --> P[System Instruction / RAG Context]
    Q --> G[Google Gemini API]
    P --> G
    G --> R[Grounded Response]
    R --> U
```

## Tech Stack

- **Language:** Python 3.10+
- **LLM & Prompting:** Google Gemini (`google-generativeai`) + System Instructions with local RAG context & guardrails
- **UI:** Streamlit (`st.chat_message`, `st.session_state`)

## Project Structure

- `app.py` — Streamlit application, `GEMINI_API_KEY` environment/secrets validation, knowledge-base loading & chat loop
- `base_conhecimento.txt` — Reference textual knowledge base used for RAG grounding
- `requirements.txt` — Python dependencies (`streamlit`, `google-generativeai`)
- `.env.example` — Required environment variable template

## Run Locally

```bash
git clone https://github.com/matheusbgoes/FinAI-Agente-de-Inteligencia-Financeira.git
cd FinAI-Agente-de-Inteligencia-Financeira
pip install -r requirements.txt
```

Set your Google AI Studio API key in the `GEMINI_API_KEY` environment variable (PowerShell / Bash):

```powershell
$env:GEMINI_API_KEY="your_api_key_here"
streamlit run app.py
```

- **Live Demo:** https://finai-matheusgoes.streamlit.app/
