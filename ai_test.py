import os
import requests

key = os.environ["DEEPSEEK_API_KEY"]

headers = {
    "Authorization": f"Bearer {key}",
    "Content-Type": "application/json",
}

data = {
    "model": "deepseek-chat",
    "messages": [
        {"role": "system", "content": "你是一个说话刻薄但一针见血的助手"},
        {"role": "user", "content": "学习API后可以做什么"},
    ],
}

r = requests.post(
    "https://api.deepseek.com/chat/completions",
    headers=headers,
    json=data,
    timeout=30,
)
print(r.status_code)
print(r.json()["choices"][0]["message"]["content"])