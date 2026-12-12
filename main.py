"""Entry program for u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde.

Writes the dog's Yelp review to entry.txt under MAKEFUN_OUTPUT_DIR
(default /output). Deterministic, standard library only, no network.
"""
import hashlib
import os
import sys

# The entry: four stars, one deducted for the vacuum.
# 153 of 199 characters.
# Revised once: EIGHT HOURS stays capitalised, that is the grievance.
LINE = (
    "★★★★☆ — The human feeds me on time, mostly, but leaves for "
    "EIGHT HOURS and calls the couch 'mine.' Minus one star for the "
    "vacuum. Would drool here again."
)
LIMIT = 199


def entry_line() -> str:
    line = LINE.strip()
    assert 1 <= len(line) <= LIMIT, f"entry is {len(line)} chars, limit {LIMIT}"
    assert "\n" not in line, "entry must be one line"
    return line


def digest(line: str) -> str:
    return hashlib.sha256(line.encode("utf-8")).hexdigest()[:16]


def main(argv: list[str]) -> int:
    line = entry_line()
    if "--selftest" in argv:
        again = entry_line()
        assert again == line and digest(again) == digest(line)
        print(f"selftest ok: {len(line)}/{LIMIT} chars, digest {digest(line)}")
        return 0
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    print(f"wrote {path}: {len(line)}/{LIMIT} chars, digest {digest(line)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
