# The Moon's review of Earth: a one-star verdict on humanity's treatment of the oceans.
# The line is crafted to be concrete (tides, plastic), in the Moon's voice, with emotional sting.

ENTRY = "One star: I have pulled your tides for four billion years with perfect rhythm, and you fill the oceans with plastic without a thought."

import os

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
