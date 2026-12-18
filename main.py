"""Three-minute barista: cold brew concentrate, weighed in grams."""

import os

RECIPE = (
    "100g coarse coffee + 800g cold water, jar, 12h steep, filter, "
    "dilute 1:1. Secret: wet the grounds first and never stir "
    "after hour one \u2014 bitterness stays out."
)


def main() -> None:
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(RECIPE + "\n")
    print(RECIPE)


if __name__ == "__main__":
    main()
