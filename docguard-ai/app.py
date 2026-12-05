import streamlit as st
from src.agente import analisar_documento, carregar_arquivo

# Configuração da Página (Capa)
st.set_page_config(
    page_title="DocGuard AI — Análise Inteligente de Documentos",
    page_icon="🛡️",
    layout="wide"
)

# --- CAPA DA APLICAÇÃO ---
st.title("🛡️ DocGuard AI — Agente de Análise de Documentos")
st.markdown("""
**Projeto Final — Curso de Inteligência Artificial Generativa**  
*Traduza contratos, termos de uso e editais para uma linguagem simples e identifique riscos antes de assinar.*
""")
st.divider()

# --- BARRA LATERAL (Fontes e Arquitetura) ---
with st.sidebar:
    st.header("📚 Fontes & Transparência")
    st.caption("O agente utiliza Grounding (ancoragem) em legislação e boas práticas contratuais:")
    with st.expander("Ver Base de Fontes"):
        st.text(carregar_arquivo("src/base_fontes.txt"))

    with st.expander("Ver Prompt (RAO + COSTAR)"):
        st.markdown(carregar_arquivo("prompt.md"))

    st.divider()
    st.subheader("⚙️ Tecnologias")
    st.markdown("""
    - **Linguagem:** Python
    - **Interface:** Streamlit
    - **LLM / API:** Groq (`llama-3.3-70b-versatile`)
    - **Versionamento:** GitHub
    - **Deploy:** Render
    """)

# --- ÁREA PRINCIPAL (Entrada do Usuário) ---
col1, col2 = st.columns([1, 2])

with col1:
    tipo_doc = st.selectbox(
        "📂 Tipo de Documento:",
        [
            "Contrato de Prestação de Serviços",
            "Contrato de Aluguel",
            "Termos de Uso / Política de Privacidade",
            "Edital ou Regulamento",
            "Outro Documento"
        ]
    )

    st.info("💡 **Dica para teste:** Você pode colar qualquer cláusula de contrato abaixo para ver o agente identificar multas, prazos e riscos.")

with col2:
    texto_usuario = st.text_area(
        "📝 Cole aqui o texto do documento ou cláusulas:",
        height=220,
        placeholder="Ex: Cláusula 5ª - Em caso de rescisão antecipada pelo CONTRATANTE, será aplicada multa de 50% sobre o valor total do contrato..."
    )

# --- PROCESSAMENTO E RESPOSTA ---
if st.button("✨ Analisar Documento com IA", type="primary", use_container_width=True):
    if len(texto_usuario.strip()) < 20:
        st.warning("⚠️ Por favor, insira um texto com pelo menos 20 caracteres para que o agente possa realizar a análise.")
    else:
        try:
            with st.spinner("O agente DocGuard AI está analisando as cláusulas..."):
                resultado = analisar_documento(texto_usuario, tipo_doc)

            st.success("✅ Análise concluída com sucesso!")
            st.divider()
            st.markdown(resultado)
            st.caption("⚖️ *Aviso: Esta análise é gerada por Inteligência Artificial para fins informativos e não substitui orientação jurídica profissional.*")

        except ValueError as erro_config:
            st.error(f"Erro de Configuração: {erro_config}")
        except Exception as erro_geral:
            st.error(f"Ocorreu um erro ao comunicar com a API da Groq: {erro_geral}")
