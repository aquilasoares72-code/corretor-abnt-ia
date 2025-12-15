import streamlit as st
import os
from datetime import datetime

# Imports das funções utilitárias
from utils.extrair_texto import extrair_texto_arquivo
from utils.correcao_ia import corrigir_texto_com_ia
from utils.formatacao_abnt import aplicar_formatacao_abnt
from utils.referencias import extrair_e_formatar_referencias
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
    st.subheader("📄 Texto Original do Trabalho")
    arquivo_texto = st.file_uploader(
        "Envie seu trabalho completo (DOCX, PDF ou TXT)",
        type=["docx", "pdf", "txt"],
        key="texto",
        help="Arquivo principal que será corrigido e formatado"
    )

with col2:
    st.subheader("📚 Fontes e Referências")
    arquivos_referencias = st.file_uploader(
        "Envie as referências utilizadas (PDF, DOCX ou .bib — vários arquivos)",
        type=["pdf", "docx", "bib"],
        accept_multiple_files=True,
        key="refs",
        help="Opcional: melhora a formatação das referências e citações"
    )

# Botão principal
if st.button("🚀 Corrigir e Formatar em ABNT", type="primary", use_container_width=True):
    if not arquivo_texto:
        st.error("❌ Por favor, envie o arquivo do texto original.")
        st.stop()

    with st.spinner("Processando seu trabalho com IA... Isso pode levar de 1 a 3 minutos ⏳"):
        try:
            # === 1. Salvar arquivo do texto original ===
            extensao = arquivo_texto.name.split('.')[-1]
            caminho_texto = f"temp/texto_original_{datetime.now().strftime('%Y%m%d_%H%M%S')}.{extensao}"
            with open(caminho_texto, "wb") as f:
                f.write(arquivo_texto.getbuffer())

            # === 2. Salvar arquivos de referências (se houver) ===
            caminhos_refs = []
            if arquivos_referencias:
                for ref in arquivos_referencias:
                    caminho_ref = f"temp/ref_{datetime.now().strftime('%Y%m%d_%H%M%S')}_{ref.name}"
                    with open(caminho_ref, "wb") as f:
                        f.write(ref.getbuffer())
                    caminhos_refs.append(caminho_ref)

            # === 3. Extrair texto bruto do trabalho ===
            texto_bruto = extrair_texto_arquivo(caminho_texto)
            if not texto_bruto.strip():
                st.error("Não foi possível extrair texto do arquivo enviado. Verifique o formato.")
                st.stop()

            # === 4. Corrigir o texto com IA ===
            texto_corrigido = corrigir_texto_com_ia(texto_bruto)

            # === 5. Processar referências (se enviadas) ===
            referencias_formatadas = ""
            if arquivos_referencias:
                referencias_formatadas = extrair_e_formatar_referencias(caminhos_refs)
            else:
                st.info("⚠️ Nenhuma referência enviada. A lista de referências ficará vazia.")

            # === 6. Montar texto final com estrutura ABNT (para preview) ===
            texto_final_preview = aplicar_formatacao_abnt(texto_corrigido, referencias_formatadas)

            # === 7. Gerar arquivo DOCX final com formatação ABNT ===
            nome_saida = f"Trabalho_ABNT_Corrigido_{datetime.now().strftime('%Y%m%d_%H%M%S')}.docx"
            caminho_saida = f"temp/{nome_saida}"
            gerar_docx_final(texto_corrigido, referencias_formatadas, caminho_saida)

            # === Sucesso! ===
            st.success("✅ Correção e formatação concluídas com sucesso!")

            # Preview do texto corrigido
            st.subheader("📝 Preview do Texto Corrigido e Formatado")
            st.markdown(texto_final_preview)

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