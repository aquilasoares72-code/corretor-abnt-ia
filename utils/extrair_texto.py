from typing import Dict, List
from docx import Document
import os
import re
from xml.etree import ElementTree


def extrair_texto_arquivo(caminho: str) -> Dict:
    """
    Extrai texto e imagens de um arquivo DOCX.
    Retorna um dicionário: { 'texto': str, 'imagens': [ { 'id': 'FIGURA_1', 'bytes': b"...", 'ext': 'png' }, ... ] }
    Insere placeholders no texto onde imagens aparecem: [FIGURA_1]
    """
    extensao = caminho.lower().split('.')[-1]
    if extensao not in ("docx", "doc"):
        return {"texto": "", "imagens": []}

    doc = Document(caminho)
    imagens: List[Dict] = []
    texto_parts: List[str] = []

    figura_counter = 0

    # Map of relationship id -> image part
    rels = doc.part.rels

    # Namespaces usados para localizar blip/embed
    ns = {
        'a': 'http://schemas.openxmlformats.org/drawingml/2006/main',
        'pic': 'http://schemas.openxmlformats.org/drawingml/2006/picture',
        'r': 'http://schemas.openxmlformats.org/officeDocument/2006/relationships'
    }

    for paragraph in doc.paragraphs:
        p_text = paragraph.text or ""

        # Verifica se o parágrafo contém imagem (busca por embed r:embed)
        p_xml = paragraph._p
        # Usar findall com QName para compatibilidade com o elemento Oxml
        blips = p_xml.findall('.//{http://schemas.openxmlformats.org/drawingml/2006/main}blip')
        if blips:
            # Para cada imagem encontrada no parágrafo, extrai e adiciona placeholder
            for blip in blips:
                embed_rid = blip.get('{http://schemas.openxmlformats.org/officeDocument/2006/relationships}embed')
                if not embed_rid:
                    continue
                part = rels.get(embed_rid)
                if not part:
                    continue
                figura_counter += 1
                img_id = f"FIGURA_{figura_counter}"
                # extrai blob da part (compatível com python-docx Relationship)
                try:
                    blob = part.target_part.blob
                except Exception:
                    blob = getattr(part._target, 'blob', None)
                # determina extensão a partir do content_type
                try:
                    content_type = part.target_part.content_type
                except Exception:
                    content_type = getattr(part._target, 'content_type', '')
                ext = 'png'
                if 'jpeg' in content_type or 'jpg' in content_type:
                    ext = 'jpg'
                elif 'png' in content_type:
                    ext = 'png'
                elif 'gif' in content_type:
                    ext = 'gif'

                imagens.append({
                    'id': img_id,
                    'bytes': blob,
                    'ext': ext
                })

                # Coloca placeholder no texto (mantendo qualquer texto já presente no parágrafo)
                if p_text.strip():
                    texto_parts.append(p_text)
                    p_text = ""
                texto_parts.append(f"[{img_id}]")

        else:
            if p_text.strip():
                texto_parts.append(p_text)

    texto_completo = '\n\n'.join(texto_parts)
    return {"texto": texto_completo, "imagens": imagens}