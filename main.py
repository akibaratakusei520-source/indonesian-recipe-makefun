"""Entry for make.fun's "One Perfect Dish: The Indonesian Recipe Bounty".

The program writes ONE concrete Indonesian recipe (at most 1000
characters) to /output/entry.txt: the dish, its ingredients with
amounts, and clear steps a home cook can follow. The recipe text
is assembled from fragments; entry.txt receives it whole, in
one unbroken block a cook can read top to bottom.
"""
import os

RECIPE = (
    "Nasi Goreng (Indonesian fried rice, serves 2): 2 cups cold cooked rice, "
    "2 eggs, 150g chicken thigh sliced, 3 shallots, 3 garlic cloves, 2 red "
    "chillies, 2 tbsp kecap manis, 1 tbsp soy sauce, 1 tsp shrimp paste, "
    "2 spring onions, oil, salt. 1) Pound shallots, garlic, chillies and "
    "shrimp paste into a paste. 2) Fry chicken in hot oil until golden, set "
    "aside. 3) Fry the paste 1 minute until fragrant. 4) Add rice, kecap "
    "manis and soy sauce; toss on high heat 3 minutes "
    "until the grains are glossy and smoky. 5) Push rice aside, "
    "scramble eggs in the pan, mix "
    "through with chicken. 6) Serve topped with spring onions and fried "
    "shallots, with cucumber and a fried egg on the side if you like it "
    "the Jakarta way."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    # make.fun collects outputs as another user: leave the file world-readable
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
