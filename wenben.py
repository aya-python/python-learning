# 文本统计工具 v1.1
import sys
from collections import Counter

# 1. 拿文件名（没传就用 sample.txt）
try:
    文件名 = sys.argv[1]
except IndexError:
    print("没给文件名，默认用 sample.txt")
    文件名 = "sample.txt"

# 2. 读文件
try:
    with open(文件名, "r", encoding="utf-8") as f:
        内容 = f.read()
except FileNotFoundError:
    print(f"找不到文件:{文件名}")
    sys.exit()

# 3. 统计
行数 = len(内容.split("\n"))
字符数 = len(内容)
单词数 = len(内容.split())
新盒子 = []
for x in 内容.lower().split():
    新盒子.append(x.strip(",.!?:"))
词频 = Counter(新盒子)
前五 = 词频.most_common(5)
if len(sys.argv) > 2:
    目标 = sys.argv[2].lower()
    print(f"{目标}出现了{词频.get(目标, 0)}次")
# 4. 写结果
with open("最终结果.txt", "w", encoding="utf-8") as f:
    f.write(f"总行数：{行数}\n")
    f.write(f"字符数：{字符数}\n")
    f.write(f"单词数：{单词数}\n")
    f.write("最常见的 5 个词：\n")
    for 词, 次 in 前五:
        f.write(f"  {词}: {次}\n")

print("统计完成，结果在 最终结果.txt")