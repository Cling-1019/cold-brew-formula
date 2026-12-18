import os

LINE = '100g coarse coffee + 800g cold water in a jar; steep 12h, filter, dilute 1:1. Secret: wet grounds first, never stir after hour one — bitterness stays out.'

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
print(LINE)
