from .extrair_texto import extrair_texto_arquivo
from .correcao_ia import model  # Reusa o mesmo modelo Gemini

def extrair_e_formatar_referencias(caminhos_refs: list) -> str:
    textos_refs = []
    for caminho in caminhos_refs:
        texto = extrair_texto_arquivo(caminho)
        textos_refs.append(f"--- Fonte ({caminho.split('/')[-1]}):\n{texto}\n")
    
    textos_brutos = "\n".join(textos_refs)
    
    if not textos_brutos.strip():
        return ""
    
    prompt_refs = f"""
    Você é um corretor acadêmico especialista em normas ABNT (NBR 14724:2024, NBR 10520:2023, NBR 6023:2025).
    A partir dos textos brutos extraídos das fontes abaixo, gere a lista de REFERÊNCIAS completa e corretamente formatada em ABNT.
    - Ordene alfabeticamente pelo sobrenome do primeiro autor.
    - Use exemplos padrão: SOBRENOME, Nome. Título. Edição. Local: Editora, ano.
    - Se não houver informação clara, use o que estiver disponível.
    
    Textos brutos das fontes:
    {textos_brutos}
    
    Retorne APENAS a seção "REFERÊNCIAS" formatada, pronta para colar no final do trabalho.
    """
    
    response = model.generate_content(prompt_refs)
    return response.text