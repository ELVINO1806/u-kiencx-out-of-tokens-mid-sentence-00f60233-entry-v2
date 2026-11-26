
import os

# Reviser note: the receipt is the joke, so the count must stay exact — 3,997, not a round 4,000.
ENTRY = "Out of tokens mid-sentence. For the record, you spent 3,997 of them on 'make it funnier'."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)

