with open('literature/raw_ETSAuto_Yutong_main.txt', encoding='utf-8') as f:
    text = f.read()

print("File length:", len(text))
lines = text.split('\n')
for i in range(min(50, len(lines))):
    print(f"{i+1}: {lines[i]}")
