"""Check step 5: the index holds labels, the filter narrows, the contents page reads like a book's.

No API calls.
Run from module1_find_the_chunks/:  python checks/check_step5.py
"""
from _util import done, fail, ok

from given import PASSAGES
from step5_label import INDEX, WORDS, contents_page, filter_index

if not isinstance(INDEX, list) or len(INDEX) != len(PASSAGES):
    fail(f"INDEX should have one entry per passage ({len(PASSAGES)})")
need = {"id", "lecture", "arc", "section", "tokens"}
if set(INDEX[0]) != need:
    fail(f"an index entry has {sorted(INDEX[0])}, want exactly {sorted(need)}", "labels only: no text in the index")
if INDEX[0]["arc"] != "Arc 1: Interfaces" or INDEX[-1]["arc"] != "Arc 2: LLM primitives":
    fail("the arcs are wrong", 'look the arc up with ARC[p["lecture"]]')
ok(f"{len(INDEX)} index entries, each holding labels and no text")

if len(filter_index(INDEX)) != len(INDEX):
    fail("filter_index with no filters should keep everything")
if len(filter_index(INDEX, lecture=1)) != 16:
    fail(f"filter_index(INDEX, lecture=1) kept {len(filter_index(INDEX, lecture=1))}, want 16")
if len(filter_index(INDEX, arc="Arc 2: LLM primitives")) != 55:
    fail("filter_index(INDEX, arc='Arc 2: LLM primitives') should keep 55")
if len(filter_index(INDEX, lecture=1, arc="Arc 2: LLM primitives")) != 0:
    fail("two filters must both match: Lecture 1 is not in Arc 2")
ok("filter_index: 183 -> 55 by arc -> 16 by lecture, and two filters combine")

page = contents_page(INDEX).splitlines()
if len(page) != 154 or page[0] != "L1 · Where we stood: week 0, two of three done":
    fail(f"the contents page has {len(page)} lines starting {page[:1]}, want 154 starting 'L1 · Where we stood: ...'",
         "one line per section, no repeats, in the notes' order")
ok("the contents page: 154 sections")

page = contents_page(INDEX, WORDS).splitlines()
if len(page) != 166 or not page[0].startswith("L1 words: Verifier, The Verifier's Law"):
    fail(f"with words, the page should have 166 lines (12 words lines), the first 'L1 words: ...'. Got {len(page)}.")
ok("with each lecture's words: 166 lines")

print("\nAnswer out loud: could you write those word lists for a course you have never taken?")
done("Step 5")
