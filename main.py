import os

TEXT = "karen, day 7 with no water and i'm crunchier than your sourdough. the cactus just offered me HIS water."

try:
    os.makedirs('/output', exist_ok=True)
    path = '/output/entry.txt'
    with open(path, 'w', encoding='utf-8') as f:
        f.write(TEXT)
except OSError:
    os.makedirs('output', exist_ok=True)
    path = 'output/entry.txt'
    with open(path, 'w', encoding='utf-8') as f:
        f.write(TEXT)
print(path)
print(TEXT)
print(len(TEXT), 'chars')
