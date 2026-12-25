import os

LINE = (
    "Grandma, I wrote your soup recipe on the back of your funeral "
    "program because I was scared I'd forget how much salt "
    "\"until it tastes right\" meant."
)


def main():
    assert 1 <= len(LINE) <= 240
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
