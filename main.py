"""One-sentence excuse, spoken by the bus that drove past the stop.

Drafting notes (written during composition, in my own words):
I tried eight angles first: a rider who asks the same route question
every morning, an umbrella shaken over the fare box, a banana peel left
on the back seat, a leaking grocery bag, a last-second sprint from a
bakery awning, a debt of carried furniture and a breakup plant, a
bag-on-the-aisle-seat sleeper, and a rider who rings the bell then asks
where the bus was going. Comparing them on comic voice, concrete
everyday detail, and single-line landing, the repeated-question idea
won: a counted number of mornings gives the bus a long-suffering
witness voice, the habit is instantly recognisable, and a short final
reversal does the punchline work without piling up clauses. The
umbrella callback was runner-up but needed more setup beats.

Revision path: the first draft squeezed the grammar ("boarded 214
mornings") and over-explained the ending; the second draft hid the
punchline behind "the other answer"; the final version adds "straight"
for exasperation, pins the habit to "this stop" so the grievance sits
exactly where the bus just drove past, and ends on the plain reversal.
"""

import os

SENTENCE = (
    "I saw you wave, but for 214 mornings straight you have climbed "
    "aboard at this stop asking if I go downtown, and today, for once, "
    "the answer was no."
)


def check(sentence: str) -> None:
    """Guard the contest shape: 1-280 characters, exactly one sentence."""
    if not 1 <= len(sentence) <= 280:
        raise ValueError(f"sentence is {len(sentence)} characters, need 1-280")
    terminators = sum(sentence.count(mark) for mark in ".!?")
    if terminators != 1 or not sentence.endswith("."):
        raise ValueError("entry must be exactly one sentence ending in a period")


def main() -> None:
    check(SENTENCE)
    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as fh:
        fh.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
