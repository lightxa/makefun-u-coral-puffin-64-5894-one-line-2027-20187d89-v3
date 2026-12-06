"""One Line, 2027: write a single bold prediction sentence to /output/entry.txt.

The entry
---------
One sharp sentence predicting GOLD in 2027. The two prior variants took
Bitcoin ($250,000, banks selling it to your grandmother) and AI (half of
all software, programmers hired back to explain it), so this variant
takes the untouched gold angle: a concrete number, $5,000 an ounce, and
a twist that rewards a second read. The AI boom is the foil, not the
subject: the smartest trade of the AI boom turns out to be the dull old
metal your grandfather buried in the backyard. The reversal (the future
belongs to the past's most boring asset) is the wit; the backyard image
is what a reader repeats the next day.

Judge criteria targeted (in the kit's published order)
-----------------------------------------------------
1. On subject: a specific prediction about gold in 2027, dated in the
   sentence itself, so it can never be read as off-topic.
2. Boldness: a flat claim with a number in it ("$5,000 an ounce"), no
   hedging and no throat clearing. The validators below reject any
   hedge word, so the sentence can only ship unhedged.
3. Wit: the reversal in the second clause. The AI boom's smartest trade
   is not a chip or a model; it is gold, the metal a grandfather
   buried in the backyard.
4. Punchiness: every word earns its place. No filler clause, no
   "experts say", no forecast-memo framing.
5. Memorability: a single image (grandfather's buried gold) that
   survives being repeated out loud the next day.

Gate: /output/entry.txt must be UTF-8 text of 1-200 characters, not
only whitespace. The validators enforce that plus the single-sentence
and no-hedging rules before anything is written.
"""

import os

ENTRY = (
    "In 2027 gold passes $5,000 an ounce, and the AI boom's smartest "
    "trade turns out to be the metal your grandfather buried in the "
    "backyard."
)

OUTPUT_PATH = "/output/entry.txt"

# The two prior variants of this entry, word for word. This variant
# must be genuinely different from both: a byte-identical entry would
# share their rate and place behind them, so distinctness is checked,
# not assumed.
KNOWN_PRIORS = (
    "Bitcoin tops $250,000 in 2027, and the banks that called it a scam "
    "will sell it to your grandmother as a retirement plan.",
    "In 2027, AI writes half of all software, and the programmers it "
    "replaced get hired back to explain to it what the software was "
    "supposed to do.",
)
HEDGES = ("might", "could", "maybe", "perhaps", "possibly", "likely",
          "may", "seems", "probably", "arguably")


def build_entry() -> str:
    """Return the entry text, stripped of any surrounding whitespace."""
    return ENTRY.strip()


def validate_length(text: str) -> None:
    """Gate rule: 1-200 characters, not only whitespace."""
    if not text or text != text.strip():
        raise ValueError("entry must not be only whitespace")
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(text)}")


def validate_single_sentence(text: str) -> None:
    """The entry must be exactly one sentence, ending in one period."""
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")


def validate_no_hedges(text: str) -> None:
    """Boldness rule: no hedge word anywhere in the entry."""
    lowered = f" {text.lower()} "
    for hedge in HEDGES:
        if f" {hedge} " in lowered:
            raise ValueError(f"entry hedges with {hedge!r}")


def validate_on_subject(text: str) -> None:
    """Judge criterion 1: the sentence must predict Bitcoin, gold or
    AI in 2027, dated in the sentence itself. An off-subject line loses
    to any on-subject prediction, so this is checked, not assumed."""
    if "2027" not in text:
        raise ValueError("entry must predict something in 2027")
    lowered = text.lower()
    if not any(subject in lowered for subject in ("bitcoin", "gold", "ai")):
        raise ValueError("entry must predict Bitcoin, gold or AI")


def validate_distinct_from_priors(text: str) -> None:
    """Variant rule: this entry must differ from both prior variants.
    A byte-identical entry would share their rate and place behind
    them, so a copy is refused here rather than at the judge."""
    if text in KNOWN_PRIORS:
        raise ValueError("entry duplicates a prior variant")


def validate_entry(text: str) -> None:
    """Run every validation; raise on the first failure."""
    validate_length(text)
    validate_single_sentence(text)
    validate_no_hedges(text)
    validate_on_subject(text)
    validate_distinct_from_priors(text)


def write_entry(text: str) -> None:
    """Write the validated entry to /output/entry.txt as UTF-8."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)


def main() -> None:
    text = build_entry()
    validate_entry(text)
    write_entry(text)


if __name__ == "__main__":
    main()
