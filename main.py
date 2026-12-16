"""Writes the one-line 3 A.M. cat text to /output/entry.txt."""

import os

ENTRY = (
    "wake up, I've moved your keys, your charger and your left sock "
    "to a place only I know, and I am ready to discuss terms."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
