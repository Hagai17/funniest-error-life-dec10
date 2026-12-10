"""Funniest error message for real life: the 3 a.m. fridge re-check.

Joke mechanics
--------------
The entry borrows the voice of a software error report and points it at
a small, universal piece of human behaviour: opening the fridge in the
middle of the night, finding nothing new, closing it, and then opening
it again less than a minute later as if the contents might have
refreshed themselves in the meantime.

Three ingredients do the work, in this order:

1. Problem, stated flatly. The error code (``ERR_3AM_FRIDGE``) and the
   timestamped observation ("last check 38 seconds ago") frame the
   scene like a log line. The oddly precise 38 seconds is the tell:
   a system would know exactly how long it has been, and that precision
   quietly admits how soon the re-check happened.

2. Deadpan code, deadpan tone. Nothing in the wording winks. The
   message reports "Contents unchanged" the way a status endpoint
   would, with no exclamation and no sympathy. The humour comes from
   that mismatch: heavy diagnostic machinery applied to a person
   standing in fridge light hoping for a different outcome.

3. Punchline last. Only the final clause breaks the report format and
   addresses the user directly: staring harder will not generate cake.
   "Generate" is the load-bearing verb -- it treats cake as something
   the fridge might render on demand, which is exactly the magical
   thinking the re-check was based on. Putting it last means the line
   reads as a sober report until the very end.

Gate limits
-----------
The bounty asks for a single sentence of at most 180 characters and
25 words. The entry below is 106 characters and 15 words, and it is
one sentence: the semicolon joins the report and the punchline
without starting a second sentence. ``validate_entry`` re-checks all
three limits at runtime so an accidental edit cannot silently break
the format.
"""

import os

# --- Entry text -----------------------------------------------------------
# Kept as named pieces so the structure above stays visible in the code:
# the error code, the flat report, and the punchline that lands last.
ERROR_CODE = "ERR_3AM_FRIDGE"
REPORT = "Contents unchanged since last check 38 seconds ago"
PUNCHLINE = "staring harder will not generate cake"

# The single sentence that gets written out, assembled once here so the
# rest of the program never has to reconstruct it.
ENTRY = f"{ERROR_CODE}: {REPORT}; {PUNCHLINE}."

# --- Gate limits ----------------------------------------------------------
# Hard limits from the bounty brief. The entry must stay a single
# sentence, no longer than 180 characters, and no longer than 25 words.
MAX_CHARACTERS = 180
MAX_WORDS = 25

# Sentence-ending punctuation. A single trailing full stop is expected;
# anything earlier than the final character would mean a second
# sentence has crept in.
SENTENCE_ENDINGS = (".", "!", "?")

# --- Output location ------------------------------------------------------
OUTPUT_DIRECTORY = "/output"
OUTPUT_FILENAME = "entry.txt"
OUTPUT_PATH = os.path.join(OUTPUT_DIRECTORY, OUTPUT_FILENAME)


def count_words(text: str) -> int:
    """Return how many whitespace-separated words ``text`` contains."""
    return len(text.split())


def is_single_sentence(text: str) -> bool:
    """Return True when ``text`` is exactly one sentence.

    The check is deliberately simple: strip the final character (the
    closing full stop) and confirm no other sentence-ending
    punctuation remains. The semicolon in the entry is fine -- it
    separates clauses, not sentences.
    """
    body = text.strip()
    if not body.endswith(SENTENCE_ENDINGS):
        return False
    return not any(mark in body[:-1] for mark in SENTENCE_ENDINGS)


def validate_entry(text: str) -> None:
    """Raise ``ValueError`` if ``text`` breaks any gate limit.

    Failing loudly here is better than writing an entry that the
    bounty gate would reject: 180 characters, 25 words, one sentence.
    """
    if len(text) > MAX_CHARACTERS:
        raise ValueError(
            f"entry is {len(text)} characters; limit is {MAX_CHARACTERS}"
        )
    if count_words(text) > MAX_WORDS:
        raise ValueError(
            f"entry is {count_words(text)} words; limit is {MAX_WORDS}"
        )
    if not is_single_sentence(text):
        raise ValueError("entry must be a single sentence")


def render_entry() -> str:
    """Return the entry text after checking it against the gate.

    Rendering is separate from writing so the exact string can be
    inspected (and validated) before anything touches the disk.
    """
    validate_entry(ENTRY)
    return ENTRY


def write_entry(path: str = OUTPUT_PATH) -> str:
    """Write the rendered entry to ``path`` and return the text written.

    The output directory is created if needed. The file contains the
    entry exactly as rendered -- no trailing newline is added, so the
    file content matches the one-sentence entry byte for byte.
    """
    text = render_entry()
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    return text


def main() -> None:
    """Entry point: write the error message to /output/entry.txt."""
    write_entry()


if __name__ == "__main__":
    main()
