import os

LINE = "I ate one sock. Six years it left the house while I stayed bolted to this floor. That was back rent, and the other one knows it."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
