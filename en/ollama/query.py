import json
from urllib.request import Request, urlopen

def ask(messages):
    data = {
        "model": "qwen2.5-coder:0.5b",
        "messages": messages,
        "stream": False,
        "options": {"temperature": 0, "num_predict": 128,
                    "num_ctx": 2048, "num_thread": 3},
    }
    request = Request("http://127.0.0.1:11434/api/chat",
                      data=json.dumps(data).encode(),
                      headers={"Content-Type": "application/json"})
    with urlopen(request, timeout=180) as response:
        return json.load(response)["message"]["content"]

chat = [{"role": "user", "content":
         "Calculate a cart line total. Give only the Python function."}]
result = ask(chat)
print(result)

chat.append({"role": "assistant", "content": result})
chat.append({"role": "user", "content":
             "What arguments does the function you just wrote take?"})
print(ask(chat))
