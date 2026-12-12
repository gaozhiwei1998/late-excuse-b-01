"""Entry for make.fun competition u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab.

Writes one funny late excuse line to /output/entry.txt (gate: 200 characters).

Why this line: three small betrayals stack better than one big
one. The calendar invite moving itself is the modern ghost story.
An alarm respecting the new time makes the phone an accomplice.
The cat on the one employable shirt is the final, furry veto.
Everyone has met at least two of these culprits. The excuse
sounds like a morning that genuinely happened to somebody.
"""
import os

LINE = "Sorry I am late: the calendar invite moved itself, my alarm respected the new time, and my cat sat on the only shirt that made me look employable."


def write_entry(line, out_dir):
    """Validate the entry line and write it to entry.txt, returning its path."""
    text = line.strip()
    if not text:
        raise ValueError("entry line is empty")
    if len(text) > 200:
        raise ValueError("entry line is over the 200-character gate")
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
