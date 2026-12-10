import sys
try:
    文件名 = sys.argv[1]
except IndexError:
    文件名 = "sample.txt"
with open(文件名 , "r" ,encoding="utf-8") as f:
    内容 = f.read()
print(len(内容))