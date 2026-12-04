# Task: Count periods in a text and print each split sentence
text = "Today I learned Python. It feels fun. Keep going tomorrow."

count = text.count(".")
print("Total periods found: " + count)

sentences = text.split(".")
for s in sentences:
    print("Sentence:" ,s)