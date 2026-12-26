"""Caught on the Night Shift — a cat secretly running a Christmas bakery.

The picture was drawn first (picture.png, 1024x1024, under 1 MiB):
an orange tabby in a tilted chef hat and flour-dusted apron, caught
mid-shift behind the counter — one paw on the oven dial, clipboard
in the other, pencil behind its ear, staring guiltily at the viewer
while three mice customers queue with coins under a CLOSED sign.
This program only copies that finished image to the output path,
using nothing but the standard library.
"""

import os
import shutil
from pathlib import Path


PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1_048_576  # gate: at most 1 MiB, 1024x1024


def validated_source() -> Path:
    source = Path(__file__).resolve().parent / "picture.png"
    data = source.read_bytes()
    assert data.startswith(PNG_SIGNATURE), "picture.png is not a PNG"
    assert len(data) <= MAX_BYTES, f"picture.png is {len(data)} bytes"
    return source


def main() -> None:
    source = validated_source()
    dest = Path(os.environ.get("OUTPUT_PATH", "/output/entry.png"))
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, dest)


if __name__ == "__main__":
    main()
