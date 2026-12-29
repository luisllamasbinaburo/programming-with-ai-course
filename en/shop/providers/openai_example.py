import os
# model.py
from openai import OpenAI

client = OpenAI()

def ask(instructions, text):
    r = client.responses.create(
        model=os.environ["LLM_MODEL"],
        max_output_tokens=16000,
        instructions=instructions,
        input=text,
        store=False,
    )
    return r.output_text.strip()
