import os

LINE = "Crisp 4 skin-on chicken thighs skin-down untouched 12 min; flip, lacquer 2 min in 3 tbsp kecap manis, squeeze ½ lime last: sticky, shattering ayam-bakar gloss."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)

print(LINE)
