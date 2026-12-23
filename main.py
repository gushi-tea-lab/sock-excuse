import os

LINE = "Six years of wet jeans crammed to my door, slammed shut, and a filter you'll clean next weekend: I ate one sock and I'm calling it back rent."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
