"""Step 6: let the model read the contents page.

Two calls. The first reads only the labels and picks where to look. The second reads only that.

Run:    python step6_index.py
        python step6_index.py "your own question about the course"
Check:  python checks/check_step6.py      (live API calls)
"""
import json
import sys

from given import METER, PASSAGES, Q2, ask_model, reset_meter
from step5_label import INDEX, WORDS, contents_page

PICK = ("Here is the contents page of our course notes. A line is one section (its lecture, then its title), "
        "or one lecture's list of words.\n\n"
        "{page}\n\n"
        'Which lines should we open to answer the question? Reply in JSON: {{"lines": [up to 3 lines, '
        "copied exactly from the contents page]}}\n\nQuestion: {question}")


def pick_sections(question, page):
    """Call 1: the model reads only the contents page and names up to 3 lines. Returns the lines it picked."""
    reply = ask_model([{"role": "user", "content": PICK.format(page=page, question=question)}], json_reply=True)
    picked = json.loads(reply["content"]).get("lines", [])
    return [line for line in picked if line in page.splitlines()]   # keep only lines that are really there


def open_sections(lines):
    """Plain code: the passages those lines point to. A section line opens that section.
    A words line ("L1 words: ...") opens that whole lecture."""
    lectures = {int(line[1:line.index(" ")]) for line in lines if " words: " in line}
    return [p for p in PASSAGES
            if p["lecture"] in lectures or f"L{p['lecture']} · {p['section']}" in lines]


def answer_from_index(question, page):
    """Call 2: only the opened passages go to the model. Returns (the answer, the lines it picked)."""
    lines = pick_sections(question, page)
    passages = open_sections(lines)
    context = "\n\n".join(f"Lecture {p['lecture']}, \"{p['section']}\"\n{p['text']}" for p in passages)
    reply = ask_model([{"role": "user", "content": "Answer the question using these passages from our course notes.\n\n"
                                                   f"{context}\n\nQuestion: {question}"}])
    return reply["content"], lines


if __name__ == "__main__":
    question = " ".join(sys.argv[1:]) or Q2
    print(question)
    for name, page in [("Labels: section titles only", contents_page(INDEX)),
                       ("Labels: section titles + each lecture's words", contents_page(INDEX, WORDS))]:
        reset_meter()
        text, lines = answer_from_index(question, page)
        print(f"\n{name}\n  the model opened: {lines}")
        print("  " + text.strip().replace("\n", "\n  ")[:400])
        print(f"  calls: {METER['calls']}, tokens in: {METER['tokens_in']:,}")
