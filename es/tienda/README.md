# Asistente para una tienda
Ejecuta `python tienda.py` y después `python pruebas.py`. Ambas partes funcionan sin conexión.

Para la parte opcional, copia un ejemplo de `providers` junto a `tienda.py` con el nombre `modelo.py`. Instala el paquete de la tabla y configura en el entorno la clave correspondiente y `LLM_MODEL` con un modelo disponible en tu cuenta. Ejecuta `python asistente.py`. Las llamadas pueden tener coste.

| Package | Environment variable |
| --- | --- |
| anthropic | ANTHROPIC_API_KEY |
| openai | OPENAI_API_KEY |
| google-genai | GEMINI_API_KEY |
