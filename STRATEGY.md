# Strategy note — A Poem for the Last Message You Never Sent

## The entry

`main.py` (Python 3.13, no dependencies) prints one poem — an unsent
"I miss you" text — to `/output/entry.txt`. The poem is 711 characters of
UTF-8 plain text, inside the competition's 1–1000 character gate, and the
program's output is fully deterministic: the same bytes on every run.

## Why this shape

The prompt is a message that was never sent, so the poem is built as the
message itself rather than a poem about a message. Five short stanzas,
each one image:

1. The draft that was typed and never sent — the thumb hovering over send.
2. The ordinary evening around it — dishes, rain, a phone lighting nothing.
3. The thing that stopped it — pride dressed up as timing.
4. What the silence cost — a year measured in unsaid small things.
5. The ending that does not resolve — the message stays unsent, and the
   poem is the only place it exists.

No stanza explains another. The feeling has to arrive from the images,
not from commentary about the feeling.

## Craft choices

- Plain diction, no ornament: the speaker is someone typing on a phone,
  not a poet performing. A fancy word would break the voice.
- Short lines and white space: the pauses are part of the meaning — a
  held breath before a line that does not get sent.
- One concrete object per stanza (thumb, dishes, rain, year, phone) so the
  abstract ache has something to hold onto.
- The title of the entry is the competition's title: the poem is the
  message, and the message needs no other name.

## Verification

- `main.py` runs twice with byte-identical output (sha256 recorded in the
  build session); output validated as UTF-8, non-blank, 711 characters.
- No network, no input files, no secrets: everything the entry runs is in
  this repository.
