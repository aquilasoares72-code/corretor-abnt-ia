import os
import google.generativeai as genai

# Configure API key from environment when available (safer than hardcoding)
api_key = os.environ.get("GENAI_API_KEY") or os.environ.get("GENAI_KEY") or "SUA_API_KEY_AQUI"
genai.configure(api_key=api_key)

model = genai.GenerativeModel('gemini-1.5-flash')  # Ou gemini-1.5-pro para melhor qualidade


def corrigir_texto_com_ia(texto_bruto: str, referencias: str = "") -> str:
    prompt = f"""
    Você é um corretor acadêmico especialista em normas ABNT (NBR 14724:2024, NBR 10520:2023, NBR 6023:2025).

    Tarefas:
    1) Corrija gramática, ortografia, pontuação, coesão e coerência do texto em português brasileiro.
    2) Ajuste espaçamento e formatação textual para seguir as normas ABNT (margens, fonte 12, espaçamento 1.5 entre linhas, títulos, recuos de parágrafo, numeração de seções quando aplicável).
    3) Preserve a estrutura de seções (Introdução, Metodologia, Resultados, Conclusão etc.).
    4) Não invente conteúdo nem remova informações relevantes.

    Imagens:
    - No texto extraído, imagens aparecem como placeholders no formato: [FIGURA_1], [FIGURA_2], ...
    - Preserve esses placeholders exatamente onde as figuras devem ficar.
    - Se possível, adicione imediatamente após cada placeholder uma sugestão de legenda no formato: [FIGURA_1|Legenda: descrição sucinta da figura]

    Saída esperada:
    - Retorne APENAS o texto corrigido e formatado em português, mantendo os placeholders de figuras e incluindo legendas no formato pedido quando aplicável.

    Texto original:
    {texto_bruto}

    Referências brutas (se houver):
    {referencias}

    IMPORTANTE: Não gere explicações adicionais, comentários ou metadados. Só o texto final formatado.
    """

    response = model.generate_content(prompt)
    return response.text