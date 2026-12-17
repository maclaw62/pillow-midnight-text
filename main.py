"""A midnight text from a pillow that has endured drool, flipping
for the cold side, and still losing to a glowing phone screen.
"""

import os

TEXT = (
    "You drooled on me, flipped me for the cold side, and still "
    "chose your phone. I want custody of the good dreams."
)


def send_text() -> None:
    target = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if target:
        os.makedirs(target, exist_ok=True)
        destination = os.path.join(target, "entry.txt")
        with open(destination, "w", encoding="utf-8") as stream:
            stream.write(TEXT + "\n")
    print(TEXT)  # one line, 111 characters (limit 140), ends with a period


if __name__ == "__main__":
    send_text()
