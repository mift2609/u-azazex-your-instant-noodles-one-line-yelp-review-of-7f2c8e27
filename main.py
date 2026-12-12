# Entry: instant noodles review their human like a restaurant.
import os

ENTRY = (
    "★★☆☆☆ Third pack this week, boiled at 2 a.m. in the unwashed mug "
    "over an essay due at nine — he calls me dinner; I'm a cry for help "
    "with a seasoning packet, and he'll be back tomorrow."
)
LIMIT = 199


def main():
    assert 1 <= len(ENTRY) <= LIMIT, f"entry length {len(ENTRY)} outside 1..{LIMIT}"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
