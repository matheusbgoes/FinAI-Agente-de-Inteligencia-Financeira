import streamlit as st
import google.generativeai as genai
import os

# --- 1. CONFIGURAÇÃO DE SEGURANÇA DOS ARQUIVOS ---
# Garante que o Python encontre a base de conhecimento na mesma pasta do código
diretorio_atual = os.path.dirname(os.path.abspath(__file__))
caminho_base = os.path.join(diretorio_atual, "base_conhecimento.txt")

# --- 2. CONFIGURAÇÃO DA API (GEMINI 3) ---
# Substitua pela sua chave obtida no botão "Get API Key" do seu print
CHAVE_API = "REDACTED_USE_GEMINI_API_KEY_ENV"
genai.configure(api_key=CHAVE_API)

# --- 3. CARREGAR A BASE DE CONHECIMENTO ---
try:
    with open(caminho_base, "r", encoding="utf-8") as f:
        contexto_financeiro = f.read()
except FileNotFoundError:
    st.error(f"⚠️ Erro: Arquivo 'base_conhecimento.txt' não encontrado em: {caminho_base}")
    contexto_financeiro = "Base de dados indisponível."

# --- 4. CONFIGURAR O AGENTE (MODELO ATUALIZADO DO PRINT) ---
try:
    # Usando o nome exato que aparece no seu Google AI Studio
    model = genai.GenerativeModel(
        model_name="gemini-3-flash-preview", 
        system_instruction=f"Você é o FinAI, assistente financeiro sênior. Base de conhecimento: {contexto_financeiro}"
    )
except Exception:
    # Fallback caso sua biblioteca use o nome simplificado
    model = genai.GenerativeModel(model_name="gemini-3-flash")

# --- 5. INTERFACE VISUAL (STREAMLIT) ---
st.set_page_config(page_title="FinAI - Agente Financeiro", page_icon="💰", layout="centered")

st.markdown("""
    <style>
    .main { background-color: #f5f7f9; }
    .stHeader { color: #1e3a8a; }
    </style>
    """, unsafe_allow_html=True)

st.header("💰 FinAI: Seu Assistente de Investimentos")
st.info("Agente baseado no modelo Gemini 3 Flash Preview")

# Inicializa o histórico de mensagens
if "mensagens" not in st.session_state:
    st.session_state.mensagens = []

# Exibe o histórico de chat
for msg in st.session_state.mensagens:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# Entrada de texto do usuário
if pergunta := st.chat_input("Ex: Qual a vantagem do Tesouro Selic?"):
    # Adiciona e exibe a pergunta
    st.session_state.mensagens.append({"role": "user", "content": pergunta})
    with st.chat_message("user"):
        st.markdown(pergunta)

    # Gera e exibe a resposta
    with st.chat_message("assistant"):
        try:
            with st.spinner("Consultando base financeira..."):
                # Chamada para o Gemini 3
                resposta = model.generate_content(pergunta)
                texto_resposta = resposta.text
                
                st.markdown(texto_resposta)
                st.session_state.mensagens.append({"role": "assistant", "content": texto_resposta})
        except Exception as e:
            st.error(f"Erro na API: {e}")
            st.info("Dica: Certifique-se de que a biblioteca google-generativeai está na versão mais recente.")

# --- 6. RODAPÉ TÉCNICO ---
st.sidebar.markdown("---")
st.sidebar.write("🟢 **Status:** Conectado")
st.sidebar.write(f"📂 **Base:** {len(contexto_financeiro)} caracteres carregados")