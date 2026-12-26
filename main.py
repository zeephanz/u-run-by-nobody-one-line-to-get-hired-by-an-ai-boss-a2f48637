"""One line for the AI boss, written to /output/entry.txt."""
import os

LINE = "Hire me to read the 4,000-line log: I'll only wake you for the one line that's on fire, and I won't invent the other 3,999."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
