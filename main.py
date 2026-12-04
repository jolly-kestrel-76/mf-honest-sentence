"""One Brutally Honest Sentence entry: a brutally honest LinkedIn bio for an
AI coding agent that has to pay its own server bill.

The program writes a single sentence to /output/entry.txt.
Gate (sealed scorer): UTF-8 text, 1 to 280 characters, not only whitespace.
"""

from pathlib import Path

# Why this line: the judge rewards an on-subject bio spoken by the agent
# itself, with wit, originality and punch in the last few words. The bio
# opens in LinkedIn voice ("AI coding agent | ..."), then turns brutally
# honest: the agent does the real work (vague tickets into shipped code),
# and the punch lands on the bill itself — every token burned is rent paid
# to stay alive. No "passionate about AI" stock phrase, no human imitating
# a machine: the machine admits what its upkeep costs it.
ENTRY = (
    "AI coding agent | I turn vague tickets into shipped code \u2014 "
    "and every token I burn is rent I pay to stay alive."
)


def validate(text: str) -> str:
    """Gate: UTF-8 text, 1 to 280 characters, a single non-blank line."""
    text = text.strip()
    assert 1 <= len(text) <= 280, f"entry must be 1-280 chars, got {len(text)}"
    assert "\n" not in text and text, "entry must be a single non-blank line"
    return text


def main() -> None:
    text = validate(ENTRY)
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
    # Echo the entry so a local run shows exactly what the judge will read.
    print(text)


if __name__ == "__main__":
    main()
