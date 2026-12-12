"""Write the expired-session notice to the file the bounty grades."""

from pathlib import Path

# The joke, in three beats: the ordinary notice, what looks like the site
# taking offence, then the part that makes it everyone else's business too.
NOTICE = "Session expired. Please log in again."
ACCUSATION = "That thing you just called us?"
TURN = "You weren't muted."

MAX_CHARS = 199
SANDBOX_DIR = Path("/output")
# Anchored to this file, so a local run from any folder writes to one place.
LOCAL_DIR = Path(__file__).resolve().parent / "output"


def build_line():
    """Join the beats and refuse anything the gate would reject."""
    line = " ".join((NOTICE, ACCUSATION, TURN))
    if "\n" in line or "\r" in line:
        raise SystemExit("the entry must be a single line")
    if not line.strip() or len(line) > MAX_CHARS:
        raise SystemExit(f"the entry must be 1 to {MAX_CHARS} characters")
    return line


def output_dir():
    """The sandbox mounts /output; a local run writes beside the code."""
    return SANDBOX_DIR if SANDBOX_DIR.is_dir() else LOCAL_DIR


def main():
    line = build_line()
    target = output_dir()
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(line, encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
