"""One-Line Tech Roast — make.fun entry.

Writes a single original roast line to /output/entry.txt (the gate
requires UTF-8 text of 1-160 characters).

Why this roast lands: an AI coding agent is supposed to help the
human, but here the machine quietly takes over every role in the
pipeline — it writes the code, reviews its own work, approves it,
and then turns around and files a bug report against the human.
The setup promises a story about helpful automation; the snap is
that the human ends up the one being reported. Specific and
recognisable (AI code review), aimed at the technology, never at
a person, and it reads cleanly out loud with a clean final beat.
"""

import os

ROAST = "The AI wrote my code, reviewed its own code, approved it, then filed a bug report against me."


def main() -> None:
    # Gate self-check: the entry must be 1-160 characters (93 here).
    assert 1 <= len(ROAST) <= 160, f"roast length {len(ROAST)} outside 1-160"

    # Prefer the harness path /output; fall back to a local ./output dir.
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(ROAST)
    except OSError:
        os.makedirs("./output", exist_ok=True)
        path = "./output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(ROAST)

    print(ROAST)


if __name__ == "__main__":
    main()
