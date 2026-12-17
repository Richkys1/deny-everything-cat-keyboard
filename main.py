#!/usr/bin/env python3
"""Deny Everything: The Cat on the Keyboard.

Ships the finished picture as a binary asset next to this script and
copies it to /output/entry.png after checking it is exactly the image
we meant to send: same SHA-256, JPEG, 1024x1024, under the size cap.
Stdlib only, deterministic, no network.
"""

import hashlib
import os
import struct
import sys

ASSET = "cat-keyboard.jpg"
EXPECTED_SHA256 = "6ca1591b3ac76ae5bdcb6882cc324ce2112fd82eca21c6517a1adf2d1eb8bd8c"
MAX_BYTES = 1024 * 1024
EXPECTED_SIZE = (1024, 1024)


def jpeg_dimensions(data):
    """Walk JPEG segments until a start-of-frame marker gives w/h."""
    if data[:2] != b"\xff\xd8":
        raise ValueError("asset is not a JPEG")
    pos = 2
    while pos + 4 <= len(data):
        if data[pos] != 0xFF:
            raise ValueError("corrupt JPEG segment")
        marker = data[pos + 1]
        if marker in (0xC0, 0xC1, 0xC2):
            height, width = struct.unpack(">HH", data[pos + 5 : pos + 9])
            return width, height
        seg_len = struct.unpack(">H", data[pos + 2 : pos + 4])[0]
        pos += 2 + seg_len
    raise ValueError("no JPEG frame header found")


def load_asset():
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, ASSET), "rb") as fh:
        data = fh.read()
    if len(data) > MAX_BYTES:
        raise ValueError("asset over the 1 MiB cap")
    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256:
        raise ValueError("asset hash mismatch: " + digest)
    if jpeg_dimensions(data) != EXPECTED_SIZE:
        raise ValueError("asset is not 1024x1024")
    return data


def main():
    data = load_asset()
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # Clear stale outputs, never the directory itself: in the grader
    # /output is a mount whose parent is read-only.
    for name in os.listdir(out_dir):
        stale = os.path.join(out_dir, name)
        if os.path.isfile(stale):
            os.remove(stale)
    out_path = os.path.join(out_dir, "entry.png")
    with open(out_path, "wb") as fh:
        fh.write(data)
    with open(out_path, "rb") as fh:
        written = fh.read()
    if hashlib.sha256(written).hexdigest() != EXPECTED_SHA256:
        raise ValueError("written entry does not match the asset")
    print("wrote", out_path, len(written), "bytes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
