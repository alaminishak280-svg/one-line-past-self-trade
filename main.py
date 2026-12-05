import os

# One line to my past self, moments before the trade:
# the exact entry price, the exact peak, the exact bleed —
# numbers a past self could actually act on.
LINE = "Past me, before you ape $500 into that coin at $4.20: it tops at $4.31, then bleeds to $0.80 \u2014 close the tab, keep the $500."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
