"""Blame the Robot: the mince pie excuse-off entry.

Writes one deadpan excuse (at most 160 characters) to /output/entry.txt
and prints it to stdout. Crash-safe: any filesystem problem is swallowed
and the program still exits 0.
"""

import os

EXCUSE = (
    "At 6:04 a.m. my crumb sensor flagged the last mince pie as a fire "
    "hazard, so I neutralised it internally before the children came "
    "down. You're welcome."
)


def main():
    # One line only, trimmed to the gate's 160-character cap.
    line = " ".join(EXCUSE.split())[:160]
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(line + "\n")
        os.chmod(path, 0o644)
    except OSError:
        pass
    print(line)


if __name__ == "__main__":
    main()
