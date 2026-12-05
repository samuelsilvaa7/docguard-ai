import os
from groq import Groq

def carregar_arquivo(caminho: str) -> str:
    with open(caminho, "r", encoding="utf-8") as arquivo:
        return arquivo.read()

def obter_modelo_ativo(client: Groq) -> str:
    modelos = client.models.list().data
    for m in modelos:
        nome = m.id.lower()
        if any(familia in nome for familia in ["llama", "qwen", "gemma", "deepseek", "mixtral", "gpt"]) and "guard" not in nome:
            return m.id
    return modelos[0].id

def analisar_documento(texto_documento: str, tipo_documento: str) -> str:
    api_key = os.environ.get("GROQ_API_KEY")
    if not api_key:
        raise ValueError("A variável de ambiente GROQ_API_KEY não foi configurada.")

    client = Groq(api_key=api_key)
    modelo_escolhido = obter_modelo_ativo(client)

    prompt_base = carregar_arquivo("prompt.md")
    fontes = carregar_arquivo("src/base_fontes.txt")

    system_prompt = f"""
    {prompt_base}

    BASE DE FONTES E CRITÉRIOS OFICIAIS PARA CONSULTA:
    {fontes}

    Instrução adicional: Cite explicitamente na seção 'Fontes e Critérios Utilizados' quais fontes da base foram aplicadas na análise.
    """

    user_prompt = f"""
    Tipo de documento informado pelo usuário: {tipo_documento}

    TEXTO DO DOCUMENTO PARA ANÁLISE:
    \"\"\"
    {texto_documento}
    \"\"\"
    """

    resposta = client.chat.completions.create(
        model=modelo_escolhido,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ],
        temperature=0.2,
    )

    return resposta.choices[0].message.content
