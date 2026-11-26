"""Entrypoint for the news-image-20261126 entry.

Builds asset/entry.png (1024x1024) from the six 26 November 2026
stories defined in render.py, then prints the output size so the
caller can confirm the render succeeded.
"""

import os
import sys

from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import render


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    out = os.path.join(here, "asset", "entry.png")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    image = render.build()
    image.save(out, format="PNG")
    check = Image.open(out)
    assert check.size == (1024, 1024), "bad size: %s" % (check.size,)
    print("wrote %s: %dx%d, %d bytes"
          % (out, image.size[0], image.size[1], os.path.getsize(out)))
    print("verified 1024x1024")


if __name__ == "__main__":
    main()
