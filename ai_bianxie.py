#1. 读key
import os
import requests
key = os.environ["DEEPSEEK_API_KEY"]

#2. 请求头
headers = {
    "Authorization":"Bearer " + key,
    "Content-type" :"application/json",
}

#3. 要发的内容
data = {
    "model": "deepseek-chat",
    "messages":[
        {"role": "system", "content": "你是一个简洁的助手"},
        {"role": "user", "content": "用一句话解释什么是 API"},
    ],
}

#4. 发 + 取
r = requests.post(
    "https://api.deepseek.com/chat/completions",
    headers=headers,
    json=data,
    timeout=30,
)
print(r.json()["choices"][0]["message"]["content"])