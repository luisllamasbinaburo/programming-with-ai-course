# Programming with AI

Companion files for the [Programming with AI course](https://www.luisllamas.es/en/programming-with-ai-course/) and the [Curso de Programación con IA](https://www.luisllamas.es/curso-programacion-con-ia/).

| Exercise | English | Español |
| --- | --- | --- |
| 1. Find a bug with a coding agent | [Shopping cart](en/cart/) | [Carrito](es/carrito/) |
| 2. Check a CSV expense report | [Expenses](en/expenses/) | [Gastos](es/gastos/) |
| 3. Combine store policies and inventory | [Shop assistant](en/shop/) | [Asistente de tienda](es/tienda/) |
| 4. Compare local model responses | [Ollama and Python](en/ollama/) | [Ollama y Python](es/ollama/) |

Use Python 3.10 or later. Open one exercise folder at a time. The cart test **fails on purpose**. The store and cart exercises run offline with the standard library. The expenses tests use pytest. Only the optional assistant connects to an external model.

Abre la carpeta de cada práctica por separado. El error inicial del carrito es intencionado. Los datos son ficticios. Guarda las claves fuera del repositorio y utiliza únicamente los datos de ejemplo para probar el asistente.

## Local chat experiment

Install [Ollama](https://ollama.com/download) and start the local service. From the repository root, run the following commands. Each script prints the model response without executing generated code.

```sh
ollama pull qwen2.5-coder:0.5b
python en/ollama/query.py
```

Para repetir la prueba en español, ejecuta `python es/ollama/consulta.py` con el servicio de Ollama en marcha. El modelo se descarga una vez. Después puedes hacer la prueba sin conexión.

Each folder includes `chats.json` with the original user and assistant turns for the room example and two cart requests. These are sample outputs, including mistakes. Results can vary by version and hardware.

Model used for the recordings: Qwen2.5 Coder 0.5B Q4_K_M, Ollama model ID `4ff64a7f502a`. The scripts use the local chat endpoint on port 11434.
