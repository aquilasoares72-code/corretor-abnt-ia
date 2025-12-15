from docx import Document
from docx.shared import Pt, Cm
from docx.enum.text import WD_PARAGRAPH_ALIGNMENT
from docx.oxml.ns import qn
import io
import re


def gerar_docx_final(texto_completo: str, imagens: list, caminho_saida: str):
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

    # Adiciona texto e trata placeholders de figuras no formato [FIGURA_n] ou [FIGURA_n|Legenda: texto]
    figura_pattern = re.compile(r"\[FIGURA_(\d+)(?:\|Legenda:\s*(.*?) )?\]", re.IGNORECASE)
    linhas = texto_completo.split('\n')
    for linha in linhas:
        linha = linha.strip()
        if not linha:
            continue

        # Cabeçalhos simples
        text = linha
        if linha.startswith('# '):
            text = linha[2:]
        elif linha.startswith('## '):
            text = linha[3:]

        # Se houver placeholder de figura na linha, insere imagem
        m = figura_pattern.search(linha)
        if m:
            idx = int(m.group(1)) - 1
            caption = None
            if m.group(2):
                caption = m.group(2).strip()

            # Se existir texto antes do placeholder, adiciona como parágrafo
            pre = figura_pattern.split(linha)[0].strip()
            if pre:
                p_pre = doc.add_paragraph(pre)
                p_pre_format = p_pre.paragraph_format
                p_pre_format.line_spacing = Pt(18)

            # Insere imagem se disponível
            if 0 <= idx < len(imagens):
                img = imagens[idx]
                image_stream = io.BytesIO(img['bytes'])
                try:
                    pic = doc.add_picture(image_stream, width=Cm(12))
                except Exception:
                    # fallback: inserir sem especificar width
                    image_stream.seek(0)
                    doc.add_picture(image_stream)

                # Centralizar a figura (o parágrafo contendo a imagem é o último)
                last_p = doc.paragraphs[-1]
                last_p.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER

                # Adiciona legenda conforme ABNT: "Figura X — descrição"
                legenda_text = f"Figura {idx+1}"
                if caption:
                    legenda_text += f" — {caption}"
                p_leg = doc.add_paragraph(legenda_text)
                p_leg.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER
                run = p_leg.runs[0]
                run.font.size = Pt(10)

            # Se houver texto após o placeholder, adiciona como parágrafo
            post_parts = figura_pattern.split(linha)
            if len(post_parts) >= 3 and post_parts[-1].strip():
                p_post = doc.add_paragraph(post_parts[-1].strip())
                p_post.paragraph_format.line_spacing = Pt(18)

            continue

        # Texto regular
        p = doc.add_paragraph(text)
        p.paragraph_format.line_spacing = Pt(18)
        if linha.startswith('# '):  # Título principal
            p.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER
            p.runs[0].bold = True
            p.runs[0].font.size = Pt(14)
        elif linha.startswith('## '):  # Seções
            p.runs[0].bold = True

    doc.save(caminho_saida)

    doc.save(caminho_saida)