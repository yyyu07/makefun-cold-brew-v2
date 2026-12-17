FORMULA = (
    "3-Minute Barista Cold Brew Concentrate: 1:5 ratio — 100g extra-coarse (breadcrumb) coffee + 500ml cold filtered water, "
    "stir once, steep 12h at room temp, paper-filter (never squeeze), dilute 1:2 with water/milk over ice; keeps 7 days chilled. "
    "Pro secret: 0.5g salt in the steep kills bitterness and lifts sweetness, no sugar needed."
)

print(FORMULA)

try:
    import os
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(FORMULA + "\n")
except Exception:
    pass
