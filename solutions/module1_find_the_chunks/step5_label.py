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

# The index: one entry per passage, holding its labels (where it sits), not its text.
INDEX = [
    {"id": p["id"], "lecture": p["lecture"], "arc": ARC[p["lecture"]], "section": p["section"], "tokens": p["tokens"]}
    for p in PASSAGES
]


def filter_index(index, lecture=None, arc=None):
    """The Amazon left rail: keep the entries whose labels match. A filter you leave as None keeps everything."""
    return [e for e in index
            if (lecture is None or e["lecture"] == lecture)
            and (arc is None or e["arc"] == arc)]


def contents_page(index, words=None):
    """The physics book's contents page: one line per section, "L<lecture> · <section>", in order, no repeats.
    If you pass words (lecture number -> list of words), each lecture's sections start with a line
    "L<lecture> words: <its words, joined with commas>"."""
    lines = []
    for e in index:
        head = f"L{e['lecture']} words: " + ", ".join(words[e["lecture"]]) if words else None
        line = f"L{e['lecture']} · {e['section']}"
        for x in (head, line):
            if x and x not in lines:
                lines.append(x)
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
