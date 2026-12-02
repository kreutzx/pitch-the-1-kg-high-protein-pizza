"""Entry for Pitch the 1 kg High-Protein Pizza.

The pitch: one kilo, 118 g of protein — the dough, the
loadings, the bake, and why the box needs two hands.
"""

import os

ENTRY_TEXT = "ONE KILO. 118 GRAMS OF PROTEIN. ZERO REGRETS. The 1 kg High-Protein Pizza loads a whole-wheat Greek-yogurt dough (300 g flour, 250 g yogurt, 40 g whey isolate) with 250 g chicken breast, 150 g low-fat mozzarella, 100 g cottage cheese blended into the tomato base, turkey pepperoni and a parmesan snow. Baked at 250°C for 12 minutes, it slices into 8 pieces of 125 g — each one a meal, every bite chewy, charred and unapologetically meaty. It is the pizza night your macros would order: meal-prep friendly, freezer friendly, and heavy enough that the box needs two hands."


def write_entry() -> str:
    """Write ENTRY_TEXT to the output dir; return the path."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY_TEXT + "\n")
    return out_path


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
