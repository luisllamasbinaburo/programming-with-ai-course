import os
# modelo.py
from google import genai

cliente = genai.Client()

def preguntar(instrucciones, texto):
    r = cliente.interactions.create(
        model=os.environ["LLM_MODEL"],
        generation_config={"max_output_tokens": 16000},
        system_instruction=instrucciones,
        input=texto,
        store=False,
    )
    return r.output_text.strip()
