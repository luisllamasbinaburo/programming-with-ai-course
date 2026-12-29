import os
# modelo.py
import anthropic

cliente = anthropic.Anthropic()

def preguntar(instrucciones, texto):
    r = cliente.messages.create(
        model=os.environ["LLM_MODEL"],
        max_tokens=16000,
        system=instrucciones,
        messages=[{"role": "user", "content": texto}],
    )
    return "".join(b.text for b in r.content if b.type == "text").strip()
