import streamlit as st
import os
from datetime import datetime

# Imports das funções utilitárias
from utils.extrair_texto import extrair_texto_arquivo
from utils.correcao_ia import corrigir_texto_com_ia
from utils.docx_generator import gerar_docx_final

# Configuração da página
st.set_page_config(
    page_title="Corretor Acadêmico ABNT com IA",
    page_icon="📚",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# Título e descrição
st.title("📚 Corretor Acadêmico ABNT com IA")
st.markdown(
    """
    Envie seu trabalho acadêmico e as referências utilizadas para:
    - Correção gramatical e estilística com IA
    - Melhoria do texto acadêmico
    - Formatação automática de referências em ABNT (NBR 6023:2025)
    - Geração de documento Word (.docx) com estrutura ABNT básica
    """
)

# Criar pasta temporária
if not os.path.exists("temp"):
    os.makedirs("temp")

# Layout em duas colunas
col1, col2 = st.columns(2)

with col1:
    st.subheader("📄 Envie seu artigo em DOCX")
    arquivo_texto = st.file_uploader(
        "Envie seu artigo (.docx)",
        type=["docx"],
        key="texto",
        help="O aplicativo aceita apenas arquivos Word (.docx) para formatação ABNT"
    )

# Botão principal
if st.button("🚀 Corrigir e Formatar em ABNT", type="primary", use_container_width=True):
    if not arquivo_texto:
        st.error("❌ Por favor, envie um arquivo .docx.")
        st.stop()

    with st.spinner("Processando seu trabalho com IA... Isso pode levar de 1 a 3 minutos ⏳"):
        try:
            # === 1. Salvar arquivo do texto original ===
            caminho_texto = f"temp/texto_original_{datetime.now().strftime('%Y%m%d_%H%M%S')}.docx"
            with open(caminho_texto, "wb") as f:
                f.write(arquivo_texto.getbuffer())

            # === 2. Extrair texto bruto e imagens do DOCX ===
            extracao = extrair_texto_arquivo(caminho_texto)
            texto_bruto = extracao.get('texto', '')
            imagens = extracao.get('imagens', [])
            if not texto_bruto.strip() and not imagens:
                st.error("Não foi possível extrair conteúdo do arquivo enviado. Verifique o .docx.")
                st.stop()

            # === 3. Corrigir o texto com IA (mantendo placeholders de figuras) ===
            texto_corrigido = corrigir_texto_com_ia(texto_bruto)

            # === 4. Gerar arquivo DOCX final com formatação ABNT e imagens ===
            nome_saida = f"Trabalho_ABNT_Formatado_{datetime.now().strftime('%Y%m%d_%H%M%S')}.docx"
            caminho_saida = f"temp/{nome_saida}"
            gerar_docx_final(texto_corrigido, imagens, caminho_saida)

            # === Sucesso! ===
            st.success("✅ Correção e formatação concluídas com sucesso!")

            # Preview do texto corrigido (parcial)
            st.subheader("📝 Preview do Texto Corrigido (parcial)")
            st.markdown(texto_corrigido[:1000] + ("..." if len(texto_corrigido) > 1000 else ""))

            # Botão de download
            with open(caminho_saida, "rb") as f:
                st.download_button(
                    label="⬇️ Baixar Trabalho Formatado em ABNT (.docx)",
                    data=f,
                    file_name="Trabalho_ABNT_Corrigido.docx",
                    mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
                    use_container_width=True
                )

        except Exception as e:
            st.error(f"❌ Ocorreu um erro durante o processamento: {str(e)}")
            st.info("Tente novamente ou verifique se os arquivos estão legíveis.")

# Rodapé
st.markdown("---")
st.caption("Desenvolvido com ❤️ usando Streamlit + Google Gemini | Normas ABNT atualizadas (2023–2025)")