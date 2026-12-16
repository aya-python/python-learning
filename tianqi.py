import json
import requests

r = requests.get("http://t.weather.itboy.net/api/weather/city/101190401")
r.encoding = "utf-8"


data = r.json()

city = data["cityInfo"]["city"]
temp = data["data"]["wendu"]
weather = data["data"]["forecast"][0]["type"]
简版 = {
    "城市": data["cityInfo"]["city"],
    "温度": data["data"]["wendu"],
    "天气": data["data"]["forecast"][0]["type"],
}
with open("天气.json", "w", encoding="utf-8") as f:
    json.dump(简版, f, ensure_ascii=False, indent=2)
