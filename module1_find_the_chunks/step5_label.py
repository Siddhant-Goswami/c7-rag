"""Step 5: label the chunks, then filter.

No model in this step. Labels and filters are plain code.

Run:    python step5_label.py
Check:  python checks/check_step5.py
"""
from given import LECTURES, PASSAGES, count_tokens

ARC = {l["number"]: l["arc"] for l in LECTURES}
# Each lecture's own list of its words: the "Words from this lecture" box on its notes page,
# written by the person who taught it. That is domain knowledge, written down.
WORDS = {l["number"]: l["words"] for l in LECTURES}

# TODO(1): the index. One entry per passage, holding its labels (where it sits), not its text.
# A list comprehension over PASSAGES. Each entry is a dict with:
#   "id", "lecture", "section", "tokens"   copied from the passage
#   "arc"                                  looked up in ARC by the passage's lecture
INDEX = ...


def filter_index(index, lecture=None, arc=None):
    """The Amazon left rail: keep the entries whose labels match. A filter you leave as None keeps everything."""
    # TODO(2): one list comprehension, two comparisons.
    raise NotImplementedError


def contents_page(index, words=None):
    """The physics book's contents page: one line per section, "L<lecture> · <section>", in order, no repeats.
    If you pass words (lecture number -> list of words), each lecture's sections start with a line
    "L<lecture> words: <its words, joined with commas>"."""
    lines = []
    for e in index:
        head = f"L{e['lecture']} words: " + ", ".join(words[e["lecture"]]) if words else None
        # TODO(3): build this entry's section line, "L1 · What was actually missing".
        # Then add head (if there is one) and the line to `lines`, each only if it is not there yet.
    return "\n".join(lines)


if __name__ == "__main__":
    tokens = lambda entries: sum(e["tokens"] for e in entries)
    print(f"No filter:              {len(INDEX):>3} passages, {tokens(INDEX):>6,} tokens")
    for arc in sorted(set(ARC.values())):
        hits = filter_index(INDEX, arc=arc)
        print(f"{arc + ':':<24}{len(hits):>3} passages, {tokens(hits):>6,} tokens")
    hits = filter_index(INDEX, lecture=1)
    print(f"{'Lecture 1:':<24}{len(hits):>3} passages, {tokens(hits):>6,} tokens")

    page = contents_page(INDEX)
    print(f"\nThe contents page: {len(page.splitlines())} lines, {count_tokens(page):,} tokens. The first ten:\n")
    print("\n".join(page.splitlines()[:10]))

    page = contents_page(INDEX, WORDS)
    print(f"\nWith each lecture's words: {len(page.splitlines())} lines, {count_tokens(page):,} tokens. The first three:\n")
    print("\n".join(page.splitlines()[:3]))
