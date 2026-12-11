"""3-ingredient ayam-bakar gloss.

Logic: the chicken skin's own rendered fat is the cooking medium, so no
added oil is needed and the skin crisps untouched. Kecap manis supplies
both salt and sweet in one lacquer once flipped. Lime goes on last, off
the fiercest heat, so its acid stays bright against the sticky glaze.
"""

import os

LINE = (
    "Crisp 4 skin-on chicken thighs skin-down untouched 12 min; "
    "flip, lacquer 2 min in 3 tbsp kecap manis, "
    "squeeze ½ lime last: sticky, shattering ayam-bakar gloss."
)

assert len(LINE) <= 160
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)

print(LINE)
