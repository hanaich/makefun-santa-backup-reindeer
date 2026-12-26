#!/usr/bin/env python3
"""Santa's Backup Reindeer: The One-Line Naming Contest.

Writes the single entry line to /output/entry.txt (the make.fun gate
path), falling back to a local output/ folder when /output is not
writable, so the entry can be tested anywhere.
"""

import os

# The entry, built for the judge brief in order: (1) it names Santa's
# backup reindeer outright and ties him to Rudolph, so the second-string
# role is unmistakable; (2) the wit is in the name itself -- "Plan B"
# fused with Bambi, the famous young deer; (3) the name is a fresh coinage,
# not a Dasher-clone or a glowing-nose pun; (4) every word after the colon
# earns its place -- adorable (Bambi), untested (a backup who has never
# flown the route), and one foggy night from promotion (the exact night
# Rudolph got the job, now the understudy's one shot at it); (5) it reads
# aloud in one breath and never explains the joke.
LINE = (
    "Meet Plan Bambi, Santa's backup for Rudolph: adorable, untested, "
    "one foggy night from promotion."
)

MAX_CHARS = 160  # gate: /output/entry.txt is UTF-8 text of 1 to 160 characters


def main() -> None:
    # Mirror the sealed gate locally so a bad edit fails here, not there.
    assert LINE.strip(), "entry must not be only whitespace"
    assert 1 <= len(LINE) <= MAX_CHARS, (
        f"entry must be 1-{MAX_CHARS} chars, got {len(LINE)}"
    )
    assert "\n" not in LINE and "\r" not in LINE, "entry must be one line"
    LINE.encode("utf-8")

    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        probe = os.path.join(out_dir, ".write-probe")
        with open(probe, "w", encoding="utf-8") as fh:
            fh.write("ok")
        os.remove(probe)
    except OSError:
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(out_dir, exist_ok=True)

    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(LINE)

    print(LINE)
    print(f"{len(LINE)} characters -> {out_path}")


if __name__ == "__main__":
    main()
