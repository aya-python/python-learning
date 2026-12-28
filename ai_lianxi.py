#1 
import os
import requests
key = os.environ["DEEPSEEK_API_KEY"]
#2
headers = {
    "Authorization" : f"Bearer {key}",
    "Content-Type" : "application/json"
}
#3
data = {
    "model":"deepseek-chat",
    "messages" : [
        {"role": "system","content":"你是一个刻薄但一针见血的助手"},
        {"role": "user" , "content" : "请跟我解释一下什么事API"}
        ]
}
#4
r = requests.post(
    "https://api.deepseek.com/chat/completions",
    headers= headers,
    json=data,
    timeout=30
)
anser = r.json()["choices"][0]["message"]
data["messages"].append(anser)
data["messages"].append({"role": "user", "content": "再说简单点"})

r2 = requests.post(
    "https://api.deepseek.com/chat/completions",
    headers= headers,
    json=data,
    timeout=30
)
#5
print(r.status_code)
print(r.text)
print(r2.json()["choices"][0]["message"]["content"])