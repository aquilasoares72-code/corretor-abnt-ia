def aplicar_formatacao_abnt(texto_corrigido: str, referencias_formatadas: str) -> str:
    """
    Adiciona estrutura básica ABNT ao texto (pré-textuais simples + referências).
    Isso é texto markdown para preview. O DOCX final será mais preciso.
    """
    estrutura = """
# TRABALHO ACADÊMICO FORMATADO EM ABNT

## Elementos pré-textuais (exemplo simplificado)

**Título do Trabalho**  
Nome do Autor  
Instituição  
Cidade  
2025

## Resumo (exemplo - substitua pelo seu)

[Insira o resumo aqui]

## Sumário

1. Introdução  
2. Desenvolvimento  
...  
Referências

## Texto Principal

""" + texto_corrigido + "\n\n## REFERÊNCIAS\n\n" + referencias_formatadas
    
    return estrutura