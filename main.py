#!/usr/bin/env python3
"""Write the locked one-sentence entry to /output/entry.txt and self-check it.

Gate (competition.yaml): /output/entry.txt is UTF-8 text of 1 to 200
characters, not only white space. The locked entry is 98 characters.
"""
import os

ENTRY = "Phone checked twice, wallet once, me zero times — I stayed exactly where you left me: on the hook."


def main() -> None:
    assert ENTRY.strip(), "entry must be non-empty"
    assert "\n" not in ENTRY, "entry must be a single line"
    assert len(ENTRY) <= 160, f"entry too long: {len(ENTRY)} chars > 160"

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    except OSError:
        # Local dry-run fallback when /output is not writable (kit env uses /output).
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")

    with open(out_path, encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY + "\n", "written file does not match locked entry"
    print(f"OK wrote {out_path}: {len(ENTRY)} chars, 1 line")


if __name__ == "__main__":
    main()
