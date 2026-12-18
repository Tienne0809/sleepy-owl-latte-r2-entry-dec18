"""Brewed to Perfection: a sleepy owl barista's first latte art.

Chase v2: painterly owl, one eye shut, crooked heart, FIRST LATTE ART sign.
Copies the shipped entry.png (1024x1024, under 1 MiB) to
/output/entry.png byte for byte. Deterministic, standard library only.
"""

import os
import shutil


def main() -> None:
    src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    os.makedirs("/output", exist_ok=True)
    assert os.path.getsize(src) <= 1048576, os.path.getsize(src)
    shutil.copyfile(src, "/output/entry.png")
    print("entry.png", os.path.getsize(src))


if __name__ == "__main__":
    main()
