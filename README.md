# 🏦 FinAI - Agente Inteligente de Educação Financeira

O **FinAI** é um assistente virtual especializado em investimentos brasileiros, desenvolvido para o desafio de projeto da **DIO**. Ele utiliza o modelo de última geração **Gemini 3 Flash** para transformar dúvidas complexas em respostas simples e didáticas.

## 🚀 Funcionalidades Principais
- **Consultoria Educacional:** Explicações sobre Selic, CDB, IPCA e Tesouro Direto.
- **RAG (Retrieval-Augmented Generation):** Respostas baseadas numa base de conhecimento local específica (`base_conhecimento.txt`).
- **Interface Intuitiva:** Chat amigável desenvolvido com Streamlit.

## 🛠️ Tecnologias
- **Linguagem:** Python 3.10+
- **IA:** Google Gemini 3 Flash (via Google AI Studio)
- **Interface:** Streamlit
- **Bibliotecas:** `google-generativeai`, `os`

## 📦 Como Instalar e Rodar
1. Clone este repositório e acesse a pasta do projeto:
   ```bash
   git clone https://github.com/matheusbgoes/FinAI-Agente-de-Inteligencia-Financeira.git
   cd FinAI-Agente-de-Inteligencia-Financeira
   ```
2. Instale as dependências (`streamlit` e `google-generativeai`):
   ```bash
   pip install -r requirements.txt
   ```
3. Configure sua chave de API do Google AI Studio (Gemini) na variável `CHAVE_API` em `app.py` (conforme indicado no comentário do arquivo; atualmente não lê variável de ambiente).
4. Execute a aplicação com o Streamlit:
   ```bash
   streamlit run app.py
   ```
