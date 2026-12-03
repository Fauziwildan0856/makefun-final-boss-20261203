"""Write the final boss name entry for make.fun.

Entry: "The Hollow Choir" -- a three-word original final boss name.
Chosen against the judge brief (most important first):
1. one to three words and nothing else;
2. epic when said aloud, like a last encounter's title;
3. memorable -- a hollow choir is an image that sticks;
4. fits a final boss -- a choir hints at scale and many voices,
   hollow hints at menace, without explaining itself;
5. fresh -- not a blend of familiar fantasy/sci-fi name parts.
"""

import os

LINE = "The Hollow Choir"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    text = LINE
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text.strip()) <= 60:
        raise ValueError("entry must be 1-60 characters")
    if not text.strip():
        raise ValueError("entry must not be whitespace only")
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
