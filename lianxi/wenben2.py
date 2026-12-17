with open("sample.txt","r", encoding="utf-8") as f:
    内容 = f.read()
    行数 = len(内容.split("\n"))
    字符数 = len(内容)
    单词数 = len(内容.split())
with open("out.txt","w",encoding="utf-8") as f:
    f.write(f"行数：{行数}\n")
    f.write(f"字符数:{字符数}\n")
    f.write(f"单词数:{单词数}\n")