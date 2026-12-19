#!/usr/bin/env python3
"""Half Rose, Half Flopped — entry for the make.fun robot bread bounty.

Writes the finished 1024x1024 picture to /output/entry.png.
The picture: a tiny flour-dusted kitchen robot, chef hat slipping,
proudly holding a sourdough loaf whose one half rose huge and crisp
while the other half deflated and droops — and the robot has not noticed.
"""
import pathlib
import shutil
import sys

HERE = pathlib.Path(__file__).resolve().parent
SOURCE = HERE / "entry.png"
TARGET = pathlib.Path("/output/entry.png")


def main() -> int:
    if not SOURCE.is_file():
        print(f"missing {SOURCE}", file=sys.stderr)
        return 1
    data = SOURCE.read_bytes()
    if not data.startswith(b"\x89PNG\r\n\x1a\n") or len(data) > 1_048_576:
        print("entry.png is not a PNG within the 1 MiB gate", file=sys.stderr)
        return 1
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SOURCE, TARGET)
    print(f"wrote {TARGET} ({TARGET.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
