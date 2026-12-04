from collections import Counter

with open("sample.txt", "r", encoding="utf-8") as f:
    text = f.read()

words = text.lower().split()
words = [w.strip(".,!?;:") for w in words]
counter = Counter(words)
print(f"共{len(counter)}个不同的词,总计{len(words)}个词")
for word, count in counter.most_common(3):
    print(word, count)