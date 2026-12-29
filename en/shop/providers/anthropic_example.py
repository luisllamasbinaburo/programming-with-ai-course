import os
# model.py
import anthropic

client = anthropic.Anthropic()

def ask(instructions, text):
    r = client.messages.create(
        model=os.environ["LLM_MODEL"],
        max_tokens=16000,
        system=instructions,
        messages=[{"role": "user", "content": text}],
    )
    return "".join(b.text for b in r.content if b.type == "text").strip()
