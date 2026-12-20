import os

LINE = (
    "Don't bother watering me now — I've already written my will, "
    "and the windowsill gets everything."
)

os.makedirs("/output", exist_ok=True)  # one line, delivered exactly as written
with open("/output/entry.txt", "w", encoding="utf-8") as fh:
    fh.write(LINE)
