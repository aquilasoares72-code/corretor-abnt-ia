import os
import google.generativeai as genai

# Configure API key from environment when available (safer than hardcoding)
api_key = os.environ.get("GENAI_API_KEY") or os.environ.get("GENAI_KEY") or "SUA_API_KEY_AQUI"
genai.configure(api_key=api_key)

model = genai.GenerativeModel('gemini-1.5-flash')  # Ou gemini-1.5-pro para melhor qualidade


def corrigir_texto_com_ia(texto_bruto: str, referencias: str = "") -> str:
    prompt = f"""
    Você é um corretor acadêmico especialista em normas ABNT (NBR 14724:2024, NBR 10520:2023, NBR 6023:2025).
    
    Corrija o seguinte texto acadêmico em português brasileiro:
    - Corrija gramática, ortografia, pontuação, coesão e coerência.
    - Melhore o estilo acadêmico: torne mais formal, objetivo e claro.
    - Mantenha a estrutura de seções (ex: Introdução, Metodologia, etc.).
    - Não adicione ou remova conteúdo relevante.
    
    Texto original:
    {texto_bruto}
    
    Se houver referências fornecidas, integre citações adequadamente (sistema autor-data).
    Referências brutas (extraídas das fontes):
    {referencias}
    
    Retorne APENAS o texto corrigido e aprimorado.
    """

    response = model.generate_content(prompt)
    return response.text