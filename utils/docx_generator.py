from docx import Document
from docx.shared import Pt, Cm
from docx.enum.text import WD_PARAGRAPH_ALIGNMENT


def gerar_docx_final(texto_completo: str, referencias: str, caminho_saida: str):
    doc = Document()

    # Use the first section to set margins
    section = doc.sections[0]
    # Config ABNT básica (NBR 14724)
    section.top_margin = Cm(3)
    section.bottom_margin = Cm(2)
    section.left_margin = Cm(3)
    section.right_margin = Cm(2)

    # Fonte Arial 12 (ou Times New Roman)
    style = doc.styles['Normal']
    font = style.font
    font.name = 'Arial'
    font.size = Pt(12)

    # Adiciona texto (simples: divide por linhas e cria parágrafos)
    for linha in texto_completo.split('\n'):
        if linha.strip():
            # Remove markdown heading markers for DOCX, keep bolding semantics
            text = linha
            if linha.startswith('# '):
                text = linha[2:]
            elif linha.startswith('## '):
                text = linha[3:]

            p = doc.add_paragraph(text)

            if linha.startswith('# '):  # Título principal
                p.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER
                p.runs[0].bold = True
                p.runs[0].font.size = Pt(14)
            elif linha.startswith('## '):  # Seções
                p.runs[0].bold = True

    # Adiciona seção de referências, se houver
    if referencias and referencias.strip():
        doc.add_page_break()
        doc.add_heading('REFERÊNCIAS', level=1)
        for linha in referencias.split('\n'):
            if linha.strip():
                doc.add_paragraph(linha)

    doc.save(caminho_saida)