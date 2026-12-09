"""Entry for make.fun competition u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef.

Writes one text to /output/entry.txt (gate: 140 chars).
"""
import os

LINE = "Sorry I'm late - my alarm went off, my bed filed for five more minutes, and the bed won the appeal."


def write_entry(line, out_dir):
    """Validate the entry line and write it to entry.txt, returning its path."""
    text = line.strip()
    if not text:
        raise ValueError("entry line is empty")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    return path


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(LINE, out_dir)


if __name__ == "__main__":
    main()
