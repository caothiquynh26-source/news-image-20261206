#!/usr/bin/env python3
"""Entry program for news-image-20261206.

Copies the front-page image this repository holds (entry.png, drawn
by build_image.py in this same session) into the grader's output
directory as entry.png. Python 3 standard library only, no network,
deterministic: the bytes written are exactly the bytes of the
repository's entry.png.

The PNG is checked before it is copied: the 8-byte signature, the
IHDR header (at most 1024x1024, sane bit depth and colour type),
every chunk's CRC, and a well-formed IEND as the final chunk. A file
that fails any check is refused with a message on stderr and a
non-zero exit code.
"""
import hashlib
import os
import shutil
import struct
import sys
import zlib

HERE = os.path.dirname(os.path.abspath(__file__))
IMAGE = os.path.join(HERE, "entry.png")
MAX_BYTES = 1_048_576
MAX_SIDE = 1024
SIGNATURE = b"\x89PNG\r\n\x1a\n"
IEND_CRC = b"\xaeB`\x82"  # the IEND chunk's stored CRC bytes


class PngError(ValueError):
    """Raised when entry.png fails a structural check."""


def sha256_file(path):
    """SHA-256 of a file, read in 64 KiB blocks."""
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        while True:
            block = handle.read(65536)
            if not block:
                break
            digest.update(block)
    return digest.hexdigest()


def verify_png(path):
    """Check the PNG end to end; return (width, height, size, sha, chunks).

    Raises PngError with a plain-English reason on the first problem.
    """
    size = os.path.getsize(path)
    if size > MAX_BYTES:
        raise PngError(f"entry.png is {size} bytes, over the 1 MiB cap")
    with open(path, "rb") as handle:
        data = handle.read()
    if data[:8] != SIGNATURE:
        raise PngError("entry.png does not start with the PNG signature")
    if len(data) < 33 or data[12:16] != b"IHDR":
        raise PngError("entry.png has no IHDR chunk first")
    if struct.unpack(">I", data[8:12])[0] != 13:
        raise PngError("entry.png has a malformed IHDR chunk")
    width, height = struct.unpack(">II", data[16:24])
    if width > MAX_SIDE or height > MAX_SIDE:
        raise PngError(f"entry.png is {width}x{height}, over 1024x1024")
    depth, colour, comp, filt, lace = data[24:29]
    if depth not in (1, 2, 4, 8, 16):
        raise PngError(f"entry.png has bit depth {depth}")
    if colour not in (0, 2, 3, 4, 6):
        raise PngError(f"entry.png has colour type {colour}")
    if comp != 0 or filt != 0 or lace not in (0, 1):
        raise PngError("entry.png has a bad IHDR compression/filter/interlace")
    # Walk every chunk, checking its CRC, until IEND.
    offset = 8
    chunks = 0
    saw_iend = False
    while offset + 8 <= len(data):
        length = struct.unpack(">I", data[offset:offset + 4])[0]
        ctype = data[offset + 4:offset + 8]
        end = offset + 12 + length
        if end > len(data):
            raise PngError(f"entry.png chunk {ctype!r} runs past the end")
        stored = data[end - 4:end]
        actual = struct.pack(">I", zlib.crc32(data[offset + 4:end - 4]) & 0xFFFFFFFF)
        if stored != actual:
            raise PngError(f"entry.png chunk {ctype!r} has a bad CRC")
        chunks += 1
        offset = end
        if ctype == b"IEND":
            saw_iend = True
            break
    if not saw_iend:
        raise PngError("entry.png has no IEND chunk")
    if offset != len(data):
        raise PngError("entry.png has bytes after its IEND chunk")
    if data[-8:-4] != b"IEND" or data[-4:] != IEND_CRC:
        raise PngError("entry.png ends without a valid IEND chunk")
    return width, height, size, sha256_file(path), chunks


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if not os.path.isfile(IMAGE):
        print("entry.png is missing next to main.py", file=sys.stderr)
        return 1
    try:
        width, height, size, digest, chunks = verify_png(IMAGE)
    except (OSError, PngError) as problem:
        print(f"entry.png rejected: {problem}", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.png")
    shutil.copyfile(IMAGE, target)
    # The copy must be byte-identical: same hash and same size.
    if sha256_file(target) != digest or os.path.getsize(target) != size:
        print("output copy differs from entry.png", file=sys.stderr)
        return 1
    print(f"entry.png: {width}x{height}, {size} bytes, {chunks} chunks, "
          f"sha256 {digest}")
    print(f"wrote {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
