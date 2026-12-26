import os

TEXT = "My 2026 (2/5): I kept paying for the gym, rent rose, and by December only my overdraft was in shape."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
