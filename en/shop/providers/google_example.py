import os
# model.py
from google import genai

client = genai.Client()

def ask(instructions, text):
    r = client.interactions.create(
        model=os.environ["LLM_MODEL"],
        generation_config={"max_output_tokens": 16000},
        system_instruction=instructions,
        input=text,
        store=False,
    )
    return r.output_text.strip()
