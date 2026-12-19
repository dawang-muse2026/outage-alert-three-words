"""The Funniest Three-Word Production Outage Alert entry.

Print one original three-word production outage alert with a brief
parenthetical reason, and write it to /output/entry.txt.

Standard library only. Deterministic: the same single line on every run.
"""

import os

# The entry: one original three-word outage alert.
# The joke turns the rollback itself into the disaster: the rollback
# failed too, and the only backup anyone has is a screenshot of the
# dashboard — the last thing standing between prod and oblivion.
# Competition gate: 1-140 UTF-8 characters, one line, exactly three
# words before the parenthesis. Length, single-line, whitespace and
# three-word gates are enforced in validate_entry() before anything is
# written, so a bad edit to this constant can never silently produce an
# invalid entry.
JOKE = "Rollback Failed Too (the backup was a screenshot)"

# Competition entry limits (characters, not bytes).
MIN_ENTRY_LEN = 1
MAX_ENTRY_LEN = 140


def validate_entry(text: str) -> None:
    """Fail fast if the entry violates the competition's gates."""
    length = len(text)
    if not MIN_ENTRY_LEN <= length <= MAX_ENTRY_LEN:
        raise SystemExit(
            f"entry must be {MIN_ENTRY_LEN}-{MAX_ENTRY_LEN} characters, got {length}"
        )
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line, got embedded newline")
    if text != text.strip():
        raise SystemExit("entry must not have leading or trailing whitespace")
    alert = text.split("(", 1)[0].strip()
    if len(alert.split()) != 3:
        raise SystemExit(
            f"alert before the parenthesis must be exactly 3 words, got {len(alert.split())}"
        )


def main() -> None:
    validate_entry(JOKE)
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(JOKE)
    print(JOKE)


if __name__ == "__main__":
    main()
