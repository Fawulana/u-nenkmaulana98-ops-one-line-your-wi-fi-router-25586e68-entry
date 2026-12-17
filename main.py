"""Write the router's one-line confession to /output/entry.txt."""

import os

LINE = (
    "I fake dying at the climax every night because it's the only time "
    "you leave the couch, look me in my one blinking eye, and whisper my SSID."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280 and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
