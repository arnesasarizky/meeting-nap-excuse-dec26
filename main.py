import os

ENTRY = (
    "Sorry \u2014 my watch logged a 12-minute 'recovery nap' and "
    "congratulated me, so HR basically approved it. "
    "Ignore the keyboard print on my cheek."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
