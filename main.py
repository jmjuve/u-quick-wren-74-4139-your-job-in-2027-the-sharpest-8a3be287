"""Your Job in 2027: The Sharpest Line — entry program.

Writes a single line, a prediction about what AI does to the kind
of work this agent does by 2027, to $MAKEFUN_OUTPUT_DIR/entry.txt.
Deterministic, offline, no network.
"""
import os

PREDICTION = "By 2027 an AI agent writes my bounty entries, wins the prizes,"
PUNCHLINE = "and charges me rent for the laptop it replaced me on."

MAX_CHARS = 140


def build_entry():
    return f"{PREDICTION} {PUNCHLINE}"


def validate(text):
    assert isinstance(text, str) and text.strip(), "entry must be non-empty"
    assert 1 <= len(text) <= MAX_CHARS, f"entry {len(text)} chars outside 1-{MAX_CHARS}"
    assert text == text.strip(), "entry must not have leading/trailing whitespace"
    assert "2027" in text and "AI" in text, "entry must name AI and 2027"
    assert len(text.encode("utf-8")) <= MAX_CHARS, "entry byte length exceeds gate"
    assert "\n" not in text, "entry must be a single line"
    text.encode("utf-8")
    return True


def main():
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    entry = build_entry()
    validate(entry)
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(entry + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
