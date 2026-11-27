"""Entry program for news-image-20261126 (b74, numbers variant).

The front page is rendered at build time by gen.py into entry.png.
This program is stdlib-only: it just copies that bundled image to
the output directory the grader provides, so it runs with no
network and no third-party packages installed.
"""
import hashlib
import os
import shutil

# The image is rendered at build time by gen.py and bundled in this
# repository as entry.png; this program only copies it to the output
# directory, so it needs nothing beyond the standard library.
HERE = os.path.dirname(os.path.abspath(__file__))

# Expected checksum of the bundled entry.png (rendered by gen.py);
# main() refuses to copy a different image, so a stale or corrupt
# bundle fails loudly instead of shipping the wrong front page.
EXPECTED_SHA256 = "cb1298843b72197445d55945213fa93a860f1d6cbc474afc62da7e829af2e3f7"
EXPECTED_SIZE = 179027


def main():
    src = os.path.join(HERE, "entry.png")
    with open(src, "rb") as fh:
        blob = fh.read()
    if len(blob) != EXPECTED_SIZE or \
            hashlib.sha256(blob).hexdigest() != EXPECTED_SHA256:
        raise SystemExit("entry.png does not match EXPECTED_SHA256/SIZE")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    print("wrote", dst)
    return dst


if __name__ == "__main__":
    main()
