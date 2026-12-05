# 1. DocGuard AI — Agente de Análise Inteligente de Documentos

## 2. Descrição
Aplicação web de Inteligência Artificial Generativa desenvolvida em Python e Streamlit, integrada à API da Groq, capaz de interpretar contratos, termos de uso e editais, traduzindo cláusulas complexas para linguagem acessível e apontando riscos.

## 3. Objetivo
Resolver a dificuldade de compreensão de documentos técnicos e jurídicos por pessoas leigas, oferecendo uma análise estruturada com resumo, alertas de risco, valores/prazos e perguntas preventivas antes da assinatura.

## 4. Tecnologias Utilizadas
- **Python 3.10+**
- **Streamlit** (Interface Web)
- **Groq API** (Inferência em nuvem)
- **Git & GitHub** (Versionamento de código)
- **Render** (Hospedagem e Deploy em nuvem)

## 5. Como Instalar
1. Clone o repositório:
   ```bash
   git clone https://github.com
   cd docguard-ai
   ```
2. Instale as dependências:
   ```bash
   pip install -r requirements.txt
   ```

## 6. Como Executar Localmente
1. Configure sua chave de API da Groq no terminal:
   - **Windows (PowerShell):** `$env:GROQ_API_KEY="sua_chave_groq"`
   - **Linux/Mac:** `export GROQ_API_KEY="sua_chave_groq"`
2. Inicie a aplicação Streamlit:
   ```bash
   streamlit run app.py
   ```

## 7. Como Utilizar
1. Selecione o tipo de documento no menu lateral esquerdo.
2. Cole o texto do documento ou contrato na caixa de texto principal.
3. Clique em **"Analisar Documento com IA"**.
4. Leia o relatório estruturado em 5 seções gerado pelo agente.

## 8. Imagens ou GIF da Aplicação
*(Adicione aqui um print da tela da sua aplicação rodando)*

## 9. Link da Aplicação Publicada
🔗 Acesse em produção: `https://onrender.com`

## 10. Possíveis Melhorias Futuras
- Suporte para upload direto de arquivos `.pdf` e `.docx`.
- Exportação do relatório de análise em formato PDF.
- Comparação lado a lado entre duas versões de um mesmo contrato.
