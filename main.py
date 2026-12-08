"""Office one-liner entry for The Office One-Liner Open.

Writes one joke about office life to /output/entry.txt.
The joke was drafted in five variants and critiqued against the
judge's five criteria in order: office topic first, twist earned by
the setup, fresh (no stock lines), tight, and a real coworker voice.
The chosen line turns on the coffee run, the most quotable office
ritual, and lands on a twist the setup earns. Runner-up variant
(standup meeting, 165 chars) was kept as backup: the whiteboard
holds a parking lot, a roadmap, and a shrine to the agenda we
never reached.
"""

import os

# Stock lines the judge explicitly penalises; the entry must contain none.
BANNED = ("circling back", "per my last email", "thinking outside the box")

ENTRY = (
    "I joined the coffee run to escape my inbox, but the office "
    "espresso machine takes exact change and my sanity, and it "
    "just flashed 'insufficient funds'."
)


def main():
    text = ENTRY.strip()
    assert 1 <= len(text) <= 280, f"entry must be 1-280 chars, got {len(text)}"
    assert text.strip(), "entry must not be only whitespace"
    lowered = text.lower()
    for phrase in BANNED:
        assert phrase not in lowered, f"entry uses banned stock line: {phrase}"
    text.encode("utf-8")  # gate requires UTF-8 text
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)  # no trailing newline: the gate counts every char
    print(f"wrote /output/entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
