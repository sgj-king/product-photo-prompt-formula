import os

TEXT = (
    "Formula: [product], centered on [surface] against [background], "
    "[palette] palette, lit by [lighting], shot from [angle] with [lens], "
    "[style], [crop] crop, sharp focus, no text, no hands.\n"
    "Example: matte sage ceramic mug with cream interior, centered on raw "
    "oak table against soft cream wall, sage-cream-oak palette, lit by "
    "diffused window light from left, shot from 45° above with 85mm lens, "
    "warm minimal editorial style, 4:5 crop, sharp focus, no text, no hands."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
