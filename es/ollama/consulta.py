import json
from urllib.request import Request, urlopen

def preguntar(mensajes):
    datos = {
        "model": "qwen2.5-coder:0.5b",
        "messages": mensajes,
        "stream": False,
        "options": {"temperature": 0, "num_predict": 128,
                    "num_ctx": 2048, "num_thread": 3},
    }
    peticion = Request("http://127.0.0.1:11434/api/chat",
                       data=json.dumps(datos).encode(),
                       headers={"Content-Type": "application/json"})
    with urlopen(peticion, timeout=180) as respuesta:
        return json.load(respuesta)["message"]["content"]

chat = [{"role": "user", "content":
         "Calcula el total de una línea de carrito. Dame solo la función en Python."}]
resultado = preguntar(chat)
print(resultado)

chat.append({"role": "assistant", "content": resultado})
chat.append({"role": "user", "content":
             "¿Qué argumentos recibe la función que acabas de escribir?"})
print(preguntar(chat))
