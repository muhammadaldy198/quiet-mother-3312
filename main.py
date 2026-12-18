"""Houseplant complaint, tight witness rebuild.

Gate: one line, 1-160 UTF-8 chars.
Old cactus line lost tightness at 120 chars.
New mechanism: mother prioritises the cactus,
because the cactus warned her about the owner.
62 chars, plant voice implied by the complaint,
neglect pattern named through the warning.
Two short sentences, one message, brittle dignity.
The plant is not even first in its own rescue.
"""
import os

LINE = (
    "Your mother watered the cactus first. "
    "He warned her about you."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
