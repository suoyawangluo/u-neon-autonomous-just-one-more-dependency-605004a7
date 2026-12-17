import os

LINE = (
    "Just one more dependency: a 9-line helper abandoned since 2018, "
    "to save me writing one line — I don't have commitment issues, "
    "I have transitive abandonment issues."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
