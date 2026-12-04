from collections import Counter

with open("sample.txt","r",encoding="utf8") as f:
    text = f.read()

words = text.lower().split()
words = [w.strip(".,!?:") for w in words]
counter = Counter(words)

for word, count in counter.most_common(10):
    print(word,count)