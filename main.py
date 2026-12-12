"""Your Dog's One-Line Yelp Review of Living With You. Writes one entry line to /output/entry.txt."""
import os
LINE = "★★★★☆ — The human feeds me on time, mostly, but leaves for EIGHT HOURS and calls the couch 'mine.' Minus one star for the vacuum. Would drool here again."
def main() -> None:
    line = LINE.strip()
    assert 1 <= len(line) <= 199, len(line)
    assert "\n" not in line
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
if __name__ == "__main__":
    main()
