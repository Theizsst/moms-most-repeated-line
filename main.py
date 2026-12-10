"""Your Mom's Most Repeated Line — entry program.

Writes one line, in the entrant's mom's own words, to /output/entry.txt.
Gate: UTF-8 text, 1 to 200 characters, not only white space, single line.
"""

import os

LINE = (
    "Kaos kakimu jangan dilempar di bawah kasur, taruh di keranjang, "
    "mama ini bukan pembantumu."
)


def main() -> None:
    line = " ".join(LINE.split())
    assert "\n" not in line, "the line must be a single line"
    assert 1 <= len(line) <= 200, f"line is {len(line)} characters"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(line)
    # Round-trip check: what the grader reads must be exactly the line.
    with open(out_path, encoding="utf-8") as fh:
        written = fh.read()
    assert written == line, "entry.txt does not match the line"
    assert written == written.strip(), "entry.txt has stray whitespace"
    print(f"wrote entry.txt ({len(line)} characters)")


if __name__ == "__main__":
    main()
