import os

LINE = (
    "Your neighbours all stand on the same glacier, sir \u2014 but this "
    "cube is yours alone: a stage, a mirror and a cocktail bar, the only "
    "ice on the berg with your name on it."
)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
