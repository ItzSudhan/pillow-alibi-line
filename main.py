"""Write a pillow's one-line alibi for making its owner late to $MAKEFUN_OUTPUT_DIR/entry.txt."""
import os

ENTRY = "Late? You sleep-talked a murder mystery into me all night. I wasn't letting your head up before you named the killer."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
