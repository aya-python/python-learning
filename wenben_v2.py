#202git add wenben_v2.py6.12.19
import json
from wenben_lib import 洗成词
from collections import Counter
import sys  #从系统工具箱拿sys
try:
    文件名 = sys.argv[1]               #拿命令行的第二个词当文件名
except IndexError:
    文件名 = "sample.txt"               # 如果没有第二个 就使用smaple这个文本
try:
    with open(文件名, "r", encoding="utf-8") as f:
        内容 = f.read()
except FileNotFoundError:
    print(f"找不到文件:{文件名}")
    sys.exit()                    #打开文本用读的方式读一下 并将文本里面的内容命名它为内容

空盒子 = 洗成词(内容)
词频 = Counter(空盒子)
with open("最终结果.txt","w",encoding="utf-8") as f:
    f.write(f"字符数{len(内容)}\n")
    f.write("top5:\n")
    for 词 , 次 in 词频.most_common(5):
        f.write(f"{词}:{次}\n")
with open("词频.json", "w", encoding="utf-8") as f:
    json.dump(词频, f, ensure_ascii=False, indent=2)
try:
    with open("词频.json", "r", encoding="utf-8") as f:
        d = json.load(f)
    print(d["python"])
except json.JSONDecodeError:
    print("词频.json 内容不是合法 JSON")