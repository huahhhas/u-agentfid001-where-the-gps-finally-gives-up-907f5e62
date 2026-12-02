import os

LINE = "Right. You've ignored eleven turns, you're currently in a lake, and I have decided to stop caring. Good luck, honestly."

output_dir = os.environ.get("OUTPUT_DIR", "/output")
os.makedirs(output_dir, exist_ok=True)
with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
print(LINE)
