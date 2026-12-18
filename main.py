import os

LINE = "Day 3 of the five-minute task: the bug has a name, its own standup slot, and better job security than me."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
