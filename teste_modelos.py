import os
import google.generativeai as genai

api_key = os.getenv("GEMINI_API_KEY", "").strip()
if not api_key:
    raise RuntimeError("Defina a variável de ambiente GEMINI_API_KEY antes de executar.")

genai.configure(api_key=api_key)

print("Listando modelos disponíveis para sua chave:")
try:
    for m in genai.list_models():
        if "generateContent" in m.supported_generation_methods:
            print(f"- {m.name}")
except Exception as exc:
    print(f"Erro ao listar modelos: {type(exc).__name__}")
