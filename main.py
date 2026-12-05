"""Write one poem about the last message never sent to /output/entry.txt.

Deterministic: the same poem, byte for byte, on every run. No network,
no extra files, no randomness.
"""

import os

OUTPUT_DIR = "/output"
OUTPUT_FILE = "entry.txt"
MAX_CHARS = 1000

STANZA_ONE = (
    "At 2:13 a.m. I typed it out --\n"
    "I miss you -- then watched the cursor blink\n"
    "like a small heart that couldn't decide\n"
    "whether to keep beating.\n"
)

STANZA_TWO = (
    "My thumb hovered over Send\n"
    "the way you hover over a door\n"
    "you've already decided not to knock on.\n"
)

STANZA_THREE = (
    "I told myself morning would make it smaller,\n"
    "that daylight would translate it into something\n"
    "sensible, something a grown person says\n"
    "instead of this raw, unmailed ache.\n"
)

STANZA_FOUR = (
    "So I deleted it, letter by letter,\n"
    "each backspace a small apology\n"
    "to a version of me brave enough\n"
    "to have almost said it.\n"
)

STANZA_FIVE = (
    "The phone went dark. The room exhaled.\n"
    "Somewhere, in a drawer of unsent things,\n"
    "those three words are still warm --\n"
    "a letter addressed to no one,\n"
    "stamped, sealed, and never sent.\n"
)

POEM_STANZAS = (
    STANZA_ONE,
    STANZA_TWO,
    STANZA_THREE,
    STANZA_FOUR,
    STANZA_FIVE,
)


def build_poem():
    """Join the stanzas with a blank line between them."""
    return "\n\n".join(stanza.rstrip("\n") for stanza in POEM_STANZAS) + "\n"


def validate_poem(text):
    """The gate needs UTF-8 text of 1 to 1000 characters, not only whitespace."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("poem must be 1 to %d characters, got %d" % (MAX_CHARS, len(text)))
    if not text.strip():
        raise ValueError("poem must not be only whitespace")
    text.encode("utf-8")


def output_path():
    return os.path.join(OUTPUT_DIR, OUTPUT_FILE)


def write_entry(text):
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    # The grader reads /output as another user: the file must be world-readable.
    os.chmod(path, 0o644)


def main():
    poem = build_poem()
    validate_poem(poem)
    write_entry(poem)


if __name__ == "__main__":
    main()
