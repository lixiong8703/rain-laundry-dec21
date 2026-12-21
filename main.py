"""Write one image: rain starts the second the laundry goes out.

The exact second, in one frame: a single small cloud parked over the
clothesline lets go of its first fat drops while the sun still shines
on the other half of the yard. The owner has just pinned the last
sock, spare clothespin still in his raised hand, staring up at a sky
that clearly waited for him to finish. One white shirt is already
spotted; the empty basket lies tipped over at his feet.

Output: /output/entry.png, 1024x1024, standard library only.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from painter import Canvas
from scene import render


def main():
    canvas = Canvas(1024, 1024)
    render(canvas)
    data = canvas.png_bytes()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.png", "wb") as fh:
        fh.write(data)
    print(f"wrote /output/entry.png ({len(data)} bytes)")


if __name__ == "__main__":
    main()
