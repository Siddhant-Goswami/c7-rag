"""Check step 6: the right passages open, and the words labels find Lecture 1.

Makes live API calls (needs GROQ_API_KEY in .env).
Run from module1_find_the_chunks/:  python checks/check_step6.py
"""
import re

from _util import done, fail, ok

from given import Q2
from step5_label import INDEX, WORDS, contents_page
from step6_index import answer_from_index, open_sections

opened = open_sections(["L1 · What was actually missing"])
if [p["id"] for p in opened] != ["L1.s05.1"]:
    fail(f"one section line should open one passage, L1.s05.1. Got {[p['id'] for p in opened]}")
opened = open_sections([l for l in contents_page(INDEX, WORDS).splitlines() if l.startswith("L9 words: ")])
if len(opened) != 16 or {p["lecture"] for p in opened} != {9}:
    fail(f"a words line should open all 16 passages of Lecture 9. Got {len(opened)}")
ok("open_sections: a section line opens a section, a words line opens a lecture")

print("Asking Q2 through the contents page with words (live, two calls)...")
text, lines = answer_from_index(Q2, contents_page(INDEX, WORDS))
if not lines:
    fail("the model picked no lines", "the reply is JSON with a 'lines' list; pick_sections is given")
if not re.search(r"\blecture\s*(1|one)\b", re.sub(r"[*_]", "", text), re.I):
    fail(f"the answer does not say Lecture 1: {' '.join(text.split())[:200]!r}",
         "print `lines`: what did it open? Run it again; if it repeats, check TODO(2)'s prompt")
ok(f"opened {lines[0][:60]}...")
ok("and answered Lecture 1, reading only what it opened")

print("\nAnswer out loud: with section titles only, it opened Lecture 9. Which label was missing?")
done("Step 6")
