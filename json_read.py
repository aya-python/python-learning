import json

with open("天气.json" , "r", encoding="utf8") as f:
    data = json.load(f)

print(data["温度"])