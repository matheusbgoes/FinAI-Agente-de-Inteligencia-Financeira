import google.generativeai as genai

# Substitua pela sua chave
CHAVE_API = "A# Insira sua chave API do Google AI Studio aqui"
genai.configure(api_key=CHAVE_API)

print("Listando modelos disponíveis para sua chave:")
try:
    for m in genai.list_models():
        if 'generateContent' in m.supported_generation_methods:
            print(f"- {m.name}")
except Exception as e:
    print(f"Erro ao listar: {e}")