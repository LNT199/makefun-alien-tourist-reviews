import os

LINE = "★☆☆☆☆ They force you to invent a secret word, then lock you out for forgetting the secret word they forced you to invent."

print(LINE)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
