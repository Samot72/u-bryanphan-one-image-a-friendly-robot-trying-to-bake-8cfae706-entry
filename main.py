"""Entry program: writes the bundled 1024x1024 artwork to /output/entry.png.

The artwork itself is drawn from scratch with PIL in art.py (run it to
regenerate entry.png); this program simply copies the finished image out,
so the gate sees exactly the picture that was reviewed.
"""
import os
import shutil

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
DST = "/output/entry.png"


def main():
    with open(SRC, "rb") as fh:
        header = fh.read(24)
    assert header[:8] == b"\x89PNG\r\n\x1a\n", "entry.png is not a PNG"
    width = int.from_bytes(header[16:20], "big")
    height = int.from_bytes(header[20:24], "big")
    assert (width, height) == (1024, 1024), f"unexpected size {width}x{height}"
    assert os.path.getsize(SRC) <= 1024 * 1024, "entry.png over the 1 MiB gate"
    os.makedirs(os.path.dirname(DST), exist_ok=True)
    shutil.copyfile(SRC, DST)
    print(f"wrote {DST} ({os.path.getsize(DST)} bytes)")


if __name__ == "__main__":
    main()
