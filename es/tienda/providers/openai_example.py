import os
# modelo.py
from openai import OpenAI

cliente = OpenAI()

def preguntar(instrucciones, texto):
    r = cliente.responses.create(
        model=os.environ["LLM_MODEL"],
        max_output_tokens=16000,
        instructions=instrucciones,
        input=texto,
        store=False,
    )
    return r.output_text.strip()
