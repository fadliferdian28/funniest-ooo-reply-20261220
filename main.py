"""Write the one-line out-of-office auto-reply entry.

The snow-globe inbox: mail settles eventually, and shaking
the globe (replying "any update?") only makes it worse.
"""

import os

ENTRY = (
    "Out of office until Monday. My inbox is now a snow globe: "
    "everything you send will settle eventually, and shaking it only makes it worse."
)


def main():
    # Gate is 1-200 characters; keep the line comfortably inside it.
    assert 1 <= len(ENTRY) <= 200
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
