#!/usr/bin/env python3
"""The one reply that ends a group chat.

Arguments end when continuing is more
embarrassing than stopping. A mock-official
ruling gives everyone a face-saving exit:
declare a winner nobody wanted, then attach
a penalty to the next reply so the feud has
nowhere left to stand without looking silly.
"""

import os

LIMIT = 280  # gate cap for this bounty
RULING = (
    "Official ruling: everyone is right, nobody is happy,",
    "and the first person to reply again is hosting dinner.",
)


def text():
    line = " ".join(RULING)
    assert len(line) <= LIMIT
    assert len(line.split()) <= 25
    return line


def main():
    target = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(target, exist_ok=True)
    with open(os.path.join(target, "entry.txt"), "w") as handle:
        handle.write(text() + "\n")
    print(text())


if __name__ == "__main__":
    main()
