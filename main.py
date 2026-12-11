import os

LINE = "Your session has expired. Please log in again: a blank form will greet you warmly, by name, as if the 40 minutes you just spent on it were something you made up."


def main():
    if "\n" in LINE or not 1 <= len(LINE) <= 199:
        raise SystemExit("entry must be one line of 1 to 199 characters")
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


main()
