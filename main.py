"""One-Line Memecoin Pitch entry.

Writes the entry text to /output/entry.txt and prints it.
"""

import os

ENTRY = "ProcrastiCoin ($LATER): the only coin guaranteed to moon tomorrow \u2014 and every tomorrow after that."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Read-back verification: the gate requires 1-160 UTF-8 chars, not only whitespace.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY, "entry.txt does not match ENTRY"
    assert 1 <= len(written) <= 160, "entry length outside 1-160 gate"
    assert written.strip(), "entry is only whitespace"
    print(ENTRY)

if __name__ == "__main__":
    main()
