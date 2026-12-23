#!/usr/bin/env python3
"""One Word for Your Wi-Fi Speed Right Now.

Writes the entry (one word for the Wi-Fi speed right now, plus a short
note of at most eight words) to /output/entry.txt and prints it.

Entry: "Pony-express. My packets ride horseback now."
  - Word: Pony-express (one word)
  - Note: "My packets ride horseback now." (5 words, 29 characters)
  - Total: 44 characters (limit 180)
"""

import os

ENTRY = "Pony-express. My packets ride horseback now."

OUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
