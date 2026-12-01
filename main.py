"""Entry for make.fun bounty "Sell Ice to a Penguin in One Line".

One line selling ice to a penguin. The angle is scarcity plus status, not
cold: the last hand-chipped cube of a ten-thousand-year glacier, numbered
and certified, that even the emperor queued twice for. The twist lands on
the last words: the cube on offer is the emperor's spare.
"""

from pathlib import Path

# Scarcity + status: a vintage, numbered cube the emperor himself queued
# for twice — a real reason for a penguin to want ice it already lives in.
TEXT = "Hand-chipped from the last vintage glacier, this cube melts slow, catches light like a chandelier, and comes numbered and certified \u2014 the emperor queued twice for one, and this is his spare."

OUT = Path("/output/entry.txt")


def check_len(text, lo=1, hi=199):
    size = len(text)
    assert lo <= size <= hi, f"entry must be {lo}-{hi} chars, got {size}"
    # One-line bounty: the pitch must stay a single line, so any newline
    # (e.g. from an accidental edit) is rejected here, not at the judge.
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    # No leading/trailing whitespace: stray spaces would pad the char count.
    assert text == text.strip(), "entry must not have leading/trailing whitespace"
    # Judge criterion 4: the pitch must not lean on the snow/cold/fish
    # jokes a hundred other lines will reach for — lock the fresh angle in.
    for banned in ("snow", "cold", "fish"):
        assert banned not in text.lower(), f"entry leans on {banned!r} cliche"
    return size


def save_line(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as fh:
        fh.write(text)


def main():
    # The pitch must sell ice to a penguin from the first word — the
    # judge's top criterion. Lock that in so a careless edit can't lose it.
    assert TEXT.startswith("Hand-chipped"), "entry must open on the pitch"
    check_len(TEXT)
    # Round-trip assert below verifies the file on disk matches TEXT exactly.
    save_line(OUT, TEXT)
    saved = OUT.read_text(encoding="utf-8")
    assert saved == TEXT, "round-trip mismatch"
    print(f"wrote {len(TEXT)} chars to {OUT}")


if __name__ == "__main__":
    main()
