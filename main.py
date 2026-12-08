"""$MYBAD - One-Line Memecoin Pitch.

Writes the entry text to /output/entry.txt: the invented memecoin name
plus its one-sentence straight-faced pitch (125 characters, inside the
1-160 gate). No coin exists and nothing is bought or sold; the whole
entry is the name and the line.
"""

import os

PITCH = "$MYBAD \u2014 the only crypto backed by a reserve of unsent apologies, guaranteed to appreciate every time you ghost your friends."


def main() -> None:
    # Self-check the sealed gate before writing: UTF-8 text of 1-160
    # characters, not only whitespace. Fail loudly here instead of
    # shipping an entry the judge never sees.
    assert 1 <= len(PITCH) <= 160, "pitch outside the 1-160 gate"
    assert PITCH.strip(), "pitch must not be only whitespace"
    # The harness writes to /output/entry.txt; when the grader stages
    # the run it points MAKEFUN_OUTPUT_DIR at its own output dir, so
    # honour that first and fall back to /output.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(PITCH)
    print(PITCH)


if __name__ == "__main__":
    main()
