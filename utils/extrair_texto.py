import pymupdf  # fitz
import docx2txt

def extrair_texto_arquivo(caminho: str) -> str:
    """
    Extrai texto de PDF, DOCX ou TXT.
    """
    extensao = caminho.lower().split('.')[-1]
    
    if extensao == "pdf":
        doc = pymupdf.open(caminho)
        texto = ""
        for page in doc:
            texto += page.get_text()
        return texto
    
    elif extensao in ["docx", "doc"]:
        return docx2txt.process(caminho)
    
    elif extensao == "txt":
        with open(caminho, "r", encoding="utf-8") as f:
            return f.read()
    
    else:
        return "[Erro: formato não suportado]"