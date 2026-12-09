"""Entry for make.fun competition u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef.

Writes one text to /output/entry.txt (gate: 140 chars).
"""
import os

LINE = "Sorry I'm late - my alarm went off, my bed filed for five more minutes, and the bed won the appeal."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
