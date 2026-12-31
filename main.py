import os

ENTRY = """Sorry I sailed right past while you were waving — my brakes and my timetable held a meeting and decided you weren't on the agenda. I owe you one stop and a window seat tomorrow."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
