"""One-Star Review of Something Essential.

Writes a single deadpan one-star review (160 characters or fewer)
of an everyday essential to /output/entry.txt.
"""

import os

REVIEW = (
    "Sleep: one star. Demands eight hours every night and repays me "
    "with dreams I never ordered."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(REVIEW)


if __name__ == "__main__":
    main()
