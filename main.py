"""make.fun entry: Your Cat's One-Line Review of Your Life Choices.

Writes the one-line review the cat would give its human's life choices,
in the cat's own voice, to /output/entry.txt. Gate: 1-199 chars.

The judge weighs the cat's voice first, then comic timing, then
originality, then economy of words, so the line judges the human's
career and money by feline priorities: sixty hours of work for a
bigger home, and the cat still prefers the box it came in. The verdict
stops where the laugh is: on the box.
"""

import os

LINE = "Two stars: he works sixty hours to afford a bigger home, then spends the evening asking why I prefer the box it came in."

assert isinstance(LINE, str) and LINE.strip(), "entry must not be blank"
assert 1 <= len(LINE) <= 199, f"entry length {len(LINE)} out of range 1-199"
assert "\n" not in LINE and "\r" not in LINE, "entry must be a single line"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
os.chmod("/output/entry.txt", 0o644)

print(LINE)
