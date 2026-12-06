import os

MAX_CHARS = 200

LINE = "I opened 47 tabs to fix one typo: 'pubic' in the company README. Tab 47 is HR, and HR is now reading the other 46 tabs."

assert 1 <= len(LINE) <= MAX_CHARS, "line must fit the 1-200 char gate"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
