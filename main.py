import os

JOKE = "My AI assistant apologized for a mistake it didn't make, in a meeting it wasn't invited to, about a project that doesn't exist."

MAX_CHARS = 280


def main():
    # Keep the entry to one line within the 280-character gate.
    text = JOKE.strip()
    assert "\n" not in text and 1 <= len(text) <= MAX_CHARS, "joke must be one line of 1-280 chars"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
