#!/usr/bin/env python3
"""The funniest one-line excuse for forgetting a birthday.

Competition: u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-826b578b
Deliverable: exactly one line, at most 200 characters, written to
``/output/entry.txt``.

The craft
---------
A weak excuse explains. A funny excuse *confesses to something worse*
while sounding completely certain it is innocent. This line is built as
a four-beat escalation, each beat making the speaker look worse while
their confidence never wavers:

1. **The denial** -- "I didn't forget your birthday:" stated flatly, as
   if what follows could possibly help. The colon promises evidence.
2. **The alibi that is really a confession** -- "I remembered three
   weeks early" -- specific, proud, and already suspicious. Nobody
   remembers three weeks early and then does nothing.
3. **The selfish centrepiece** -- "ate a whole cake alone in your
   honour" -- the celebration happened, the guest of honour simply was
   not invited. "Alone" and "in your honour" do the heavy lifting:
   devotion and greed in the same breath.
4. **The bureaucratic punch** -- "my brain had filed you under
   'handled.'" The final word reframes a friend as a closed ticket.
   It is the coldest possible ending delivered as a clerical
   misunderstanding, which is what makes it land.

Why this shape wins pairwise judging: it is unmistakably on-subject in
the first five words, it sounds like a real person talking (contractions,
a colon, a quoted filing label), and the mechanism -- celebrating so
early and so selfishly that the actual day felt already dealt with -- is
fresher than the usual reminder-failed / calendar-failed / dog-ate-it
family, all of which are banned below so the line can never drift into
them during an edit.

Validation is part of the joke's delivery system: the beats must appear
in order, no banned cliche may sneak in, and the file is read back and
compared byte-for-byte before the program reports success. Standard
library only; no network, no randomness -- the same line every run.
"""

from pathlib import Path

ENTRY = (
    "I didn't forget your birthday: I remembered three weeks early, "
    "ate a whole cake alone in your honour, and by the actual day "
    "my brain had filed you under 'handled.'"
)

MAX_CHARS = 200
OUTPUT_PATH = Path("/output/entry.txt")

# The four comic beats, in the only order that works: denial, proud
# alibi, selfish celebration, bureaucratic punch on the final word.
BEATS = (
    "I didn't forget your birthday:",
    "remembered three weeks early",
    "ate a whole cake alone in your honour",
    "filed you under 'handled.'",
)

# Familiar excuses this entry deliberately refuses to be. If an edit
# ever introduces one, the program fails loudly instead of shipping a
# weaker, borrowed joke.
BANNED_CLICHES = (
    "i was busy",
    "facebook",
    "reminder didn't",
    "didn't remind me",
    "dog ate",
    "leap year",
    "time zone",
    "calendar",
    "alarm",
    "sorry",
)


def validate(entry: str) -> None:
    """Raise ValueError unless *entry* is one valid, on-beat line."""
    if not entry or not entry.strip():
        raise ValueError("entry is empty")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be exactly one line")
    if len(entry) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(entry)} characters; limit is {MAX_CHARS}"
        )
    if entry != entry.strip():
        raise ValueError("entry has leading or trailing whitespace")

    lowered = entry.lower()
    for cliche in BANNED_CLICHES:
        if cliche in lowered:
            raise ValueError(f"banned cliche present: {cliche!r}")

    position = -1
    for beat in BEATS:
        found = entry.find(beat, position + 1)
        if found == -1:
            raise ValueError(f"missing or out-of-order beat: {beat!r}")
        position = found

    if not entry.endswith("'handled.'"):
        raise ValueError("the punch word must be the final word")


def main() -> None:
    validate(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY + "\n", encoding="utf-8")

    # Read back and verify: what the judge reads must be exactly the
    # validated line, one line, within the character limit.
    written = OUTPUT_PATH.read_text(encoding="utf-8")
    lines = written.splitlines()
    if lines != [ENTRY]:
        raise RuntimeError(f"read-back mismatch: {lines!r}")
    validate(lines[0])
    print(f"wrote {len(ENTRY)}-character entry to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
