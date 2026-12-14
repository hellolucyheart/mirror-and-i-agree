"""The Funniest One-Line Note You'd Stick on a Bathroom Mirror.

Writes one bathroom-mirror note to /output/entry.txt. The gate
allows 1 to 140 characters; the judge weighs, in order, a real
note someone would actually stick up for a person they care
about, funny on the first read without meanness or straining,
warm and human, a voice specific enough to belong to someone,
and readable at a glance.

Candidates drafted, then cut against that order and the field's
crowded clusters (bedhead masterpieces, toothpaste caps left
off, "morning, gorgeous", duvet and breakfast thieves):
- Coffee made, keys by the fruit bowl, hair doing that thing
  again: warm and true, but it is three small notes stapled
  together and none of them is the joke.
- Glasses left on the fridge, try seeing today in HD: a clean
  laugh, yet the warmth is only implied and the teasing sits
  closer to a scolding than a mirror note should.
- The plant you swore you'd water has started writing its
  will: funny and specific, but it reads as a gag first and a
  note to a loved one second.
- Talking to the kettle like it owes you money: a real voice,
  though the kettle steals the scene from the person the note
  is for.
The mirror-agreement line won because it uses the one thing
every reader of the note is already looking at. "Morning,
love" makes it a note before it is a joke; the mirror seconding
"you're doing better than you think" turns the morning
self-inspection into someone in your corner, which is the
warmth the brief asks for; and "Also, floss. We both insist."
lands the laugh in the same bathroom, in a dry second voice,
without a drop of meanness. Nothing needs unpacking, and the
two short beats at the end give it a rhythm a generic template
does not have.
"""

import os

ENTRY = (
    "Morning, love. The mirror and I agree: you're doing better "
    "than you think. Also, floss. We both insist."
)


def main() -> None:
    # Gate guard: 1-140 characters, one line, not blank. Checked
    # here so a future edit to ENTRY fails loudly at build time
    # instead of silently at the sealed scorer.
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    assert "\n" not in ENTRY
    assert ENTRY.strip() == ENTRY and ENTRY.strip()
    # Readable at a glance: single spaces only, so the note never
    # wraps oddly or shows a gap when copied onto a sticky note.
    assert "  " not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
