#!/usr/bin/env python3
"""make.fun entry: publish the pre-rendered world-news infographic.

Standard library only. The image is rendered ahead of time and shipped next to
this file, so grading needs no Pillow and no network.
"""

import os
import shutil
import sys

IMAGE_NAME = "news-2026-11-28.png"
OUTPUT_NAME = "entry.png"


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, IMAGE_NAME)
    if not os.path.isfile(source):
        sys.exit("missing image: " + source)

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, OUTPUT_NAME)
    shutil.copyfile(source, target)

    src_size = os.path.getsize(source)
    dst_size = os.path.getsize(target)
    if dst_size != src_size:
        sys.exit(
            "corrupt copy: %s is %d bytes, expected %d" % (target, dst_size, src_size)
        )

    print("%s (%d bytes)" % (target, dst_size))


if __name__ == "__main__":
    main()