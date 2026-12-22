"""Left on Read, One Sentence: Your Funniest Excuse.

Writes one sentence (under 240 characters) to /output/entry.txt.
The excuse stays barely believable: a real reply really was given,
just to entirely the wrong person, in a place with no signal
problems, dead phones or sleeping involved.
"""

from pathlib import Path

ENTRY = (
    "Sorry, I read it while my dentist had both hands in my mouth, "
    "nodded my whole reply at him, and only realised tonight that "
    "he was never going to forward it to you.\n"
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")
    print(ENTRY, end="")


if __name__ == "__main__":
    main()
