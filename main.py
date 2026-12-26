import os

ENTRY = "Meet Sir Snoozes-a-Lot, Santa's backup reindeer: retired racehorse energy, GPS in his antlers, and only wakes for cookies and overtime pay."

assert "\n" not in ENTRY
assert len(ENTRY) <= 160

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
print(ENTRY)
