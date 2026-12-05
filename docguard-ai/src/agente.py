
import os
from groq import Groq

def carregar_arquivo(caminho: str) -> str:
    with open(caminho, "r", encoding="utf-8") as arquivo:
        return arquivo.read()

def obter_modelo_ativo(client: Groq) -> str:
    modelos = [m.id for m in client.models.list().data]
    for m in modelos:
        if "llama" in m.lower() and "guard" not in m.lower():
            return m
    for m in modelos:
        if any(f in m.lower() for f in ["gemma", "mixtral", "gpt", "qwen"]) and "guard" not in m.lower():
            return m
    return modelos[0]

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

    Instrução adicional: Seja objetivo e cite na seção 'Fontes e Critérios Utilizados' quais fontes da base foram aplicadas.
    """

    user_prompt = f"""
    Tipo de documento: {tipo_documento}

    TEXTO DO DOCUMENTO:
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
        max_tokens=700,
    )

    return resposta.choices[0].message.content
