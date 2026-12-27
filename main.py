import os

LINE = (
    "'Gimme Shelter,' six winters in my headphones: my sister Nadia taught "
    "me 2:59 — Merry Clayton's voice cracking on 'murder,' Mick's 'woo.' "
    "She moved out in 2021; I still restart before the ending."
)


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
