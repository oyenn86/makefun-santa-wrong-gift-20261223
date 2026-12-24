import os

LINE = "Ho ho—sorry! The elves let autocorrect run my nice list, so your toy train became a toe drain, and I delivered it with total confidence."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
