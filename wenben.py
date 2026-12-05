# 文本统计工具 v1.1
#打开sample.txt，把内容读出来
with open("sample.txt","r",encoding="utf-8") as f:
    内容 = f.read()
#用换行切开，数一数有几段
行数 = len(内容.split("\n"))
#直接数字符
字符数 = len(内容)
#用空格切开，数一数单词数
单词数 = len(内容.split())
#把三个数写进 统计结果.txt
with open("最终结果.txt","w",encoding="utf-8") as f:
    f.write(f"总行数：{行数}\n")
    f.write(f"字符数：{字符数}\n")     
    f.write(f"单词数：{单词数}\n")