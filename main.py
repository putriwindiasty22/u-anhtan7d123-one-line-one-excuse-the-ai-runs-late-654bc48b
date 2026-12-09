import os

ENTRY = "Sorry I'm late — I asked myself a clarifying question about the shortcut and now it's 9:47 and I still haven't left."

assert 1 <= len(ENTRY) <= 140, "ENTRY must be 1-140 characters"
assert ENTRY.strip(), "ENTRY must not be only whitespace"
assert "\n" not in ENTRY, "ENTRY must be a single line"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(f"Wrote {len(ENTRY)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
