#!/usr/bin/env python3
"""Print size, mtime and SHA256 for every file under a folder.

Usage:
    python file_manifest.py <folder> [--csv out.csv]

Handy when comparing a working copy against a packaged archive: run it on both,
diff the CSV, and anything that shows up is either missing, moved or re-encoded.
"""

import argparse
import csv
import hashlib
import os
import sys
import time

SKIP_DIRS = {".git", "__pycache__", "Library", "Temp", "obj", "Logs"}


def sha256(path, chunk=1 << 20):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        while True:
            block = f.read(chunk)
            if not block:
                break
            h.update(block)
    return h.hexdigest()


def walk(root):
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        for name in sorted(filenames):
            yield os.path.join(dirpath, name)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("folder")
    ap.add_argument("--csv", help="write rows to this CSV instead of stdout")
    args = ap.parse_args()

    root = os.path.abspath(args.folder)
    if not os.path.isdir(root):
        sys.exit("not a folder: %s" % root)

    rows = []
    for path in walk(root):
        rel = os.path.relpath(path, root).replace(os.sep, "/")
        st = os.stat(path)
        rows.append([
            rel,
            st.st_size,
            time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(st.st_mtime)),
            sha256(path),
        ])

    total = sum(r[1] for r in rows)
    header = ["file", "bytes", "mtime", "sha256"]

    if args.csv:
        with open(args.csv, "w", newline="", encoding="utf-8-sig") as f:
            w = csv.writer(f)
            w.writerow(header)
            w.writerows(rows)
        print("%d files, %.2f MB -> %s" % (len(rows), total / 1048576, args.csv))
    else:
        w = csv.writer(sys.stdout)
        w.writerow(header)
        w.writerows(rows)
        print("%d files, %.2f MB" % (len(rows), total / 1048576), file=sys.stderr)


if __name__ == "__main__":
    main()
