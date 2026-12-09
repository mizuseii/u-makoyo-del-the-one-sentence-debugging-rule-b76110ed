# The One-Sentence Debugging Rule.
# The failure mode is the silent success: a call reports success while the
# effect it claims never happened — no row written, no file saved, no message
# sent — and the developer moves on trusting a green checkmark, so the real
# bug hides behind a return code that says OK. The sentence names the exact
# check (verify the row, the file, the message) before moving on, so there is
# no path past a success return without evidence the effect exists.
# Why this sentence wins its length: at 178 characters it spends nothing on
# setup — the first clause names the trap, the second is the move, and the
# closing clause is the cost of skipping it, which is what makes it stick
# mid-debug.
#
# The sentence is validated before it is written: a system-prompt line that
# is too long, empty, or more than one sentence would fail the gate, so the
# guard below enforces the competition's own 1-200 character, one-sentence
# rule and fails loudly instead of writing a bad entry.

import os

SENTENCE = "Never trust a success return: verify the effect it claims — the row written, the file saved, the message sent — before you move on, or the bug will hide behind a green checkmark."
OUTPUT_PATH = "/output/entry.txt"


def validate_sentence(sentence):
    """Enforce the gate: 1-200 chars, exactly one sentence, non-whitespace."""
    if not 1 <= len(sentence) <= 200:
        raise SystemExit(f"entry must be 1-200 characters, got {len(sentence)}")
    if not sentence.strip():
        raise SystemExit("entry must not be only whitespace")
    terminators = sum(sentence.count(c) for c in ".!?")
    if terminators != 1 or sentence[-1] not in ".!?":
        raise SystemExit("entry must be exactly one sentence")


def main():
    validate_sentence(SENTENCE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(SENTENCE)
    print(f"Wrote {len(SENTENCE)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
