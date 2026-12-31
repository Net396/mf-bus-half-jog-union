"""Your Bus Drove Right Past Your Stop - One-Sentence Excuse.

The bus speaks for itself, so the excuse needs a culprit's
voice: petty, bureaucratic, and oddly proud of itself. Gemini
(Neon) offered the commuter ritual of the desperate half-jog
plus a union contract that forbids rewarding confidence; I
kept both, tightened the wording so the punchline lands on
the last word, and let the eye contact open the sentence so
the rider knows the bus saw them, weighed them, and rolled on
anyway. The half-jog is the tell: every commuter knows it.
"""
import os

TEXT = (
    "We made eye contact, you skipped the desperate half-jog, "
    "and my union contract forbids rewarding that kind of confidence."
)


def main():
    # One sentence only: a single full stop at the very end,
    # comfortably inside the 200-character gate for the entry.
    assert "\n" not in TEXT and 1 <= len(TEXT) <= 200, len(TEXT)
    assert TEXT.endswith(".") and TEXT.count(".") == 1, TEXT
    out = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get(
        "OUTPUT_DIR", "/output"
    )
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
