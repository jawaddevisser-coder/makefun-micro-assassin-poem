"""A Poem for the Last Message You Never Sent — one poem.

Writes the poem to /output/entry.txt.
Standard library only; no network.
"""

import os

POEM = """The Draft

I typed it at 2 a.m. —
three words, then backspaced them all.
I miss you.
Too small to carry everything,
too big to send.

The cursor blinked like a held breath.
Somewhere, your phone stayed dark,
and the unsent words learned to live
in the quiet between us,
folded small as a note
I still carry in my pocket,
unread, unanswered, mine.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(POEM)


if __name__ == "__main__":
    main()
