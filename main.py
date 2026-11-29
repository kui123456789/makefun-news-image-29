"""Entry point: copy the pre-rendered entry.png to the output directory.

Standard library only. The image is rendered by draw.py at build time
and shipped in this repository; this program only copies its bytes,
so two runs always write identical output.
"""
import os
import shutil
import sys


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)


if __name__ == "__main__":
    sys.exit(main())
