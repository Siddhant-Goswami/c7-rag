"""Check step 6: your pick finds at least 9 of 10, and no question sends more than 2,000 tokens.

No API calls.
Run from module3_build_the_search/:  python checks/check_step6.py
"""
from _util import done, fail, ok

from given import BY_ID, GOLDEN, tokens_of
from step6_your_call import sent_for

sent = {}
for q in GOLDEN:
    got = sent_for(q)
    if not isinstance(got, list) or not got or not all(isinstance(i, str) and i in BY_ID for i in got):
        fail("pick must return a list of passage ids, like by_meaning[:3]")
    sent[q["id"]] = got
ok("returns a list of passage ids for every question")
most = max(tokens_of(v) for v in sent.values())
if most > 2000:
    fail(f"one question sends {most:,} tokens", "keep fewer passages")
ok(f"no question sends more than 2,000 tokens (the most is {most:,})")
found = [q["id"] for q in GOLDEN if any(g in sent[q["id"]] for g in q["gold"])]
if len(found) < 9:
    fail(f"found {len(found)} of 10", "try by_words[:1] + by_meaning[:3], then change the two numbers")
avg = round(sum(tokens_of(v) for v in sent.values()) / len(sent))
ok(f"found {len(found)} of 10, at about {avg:,} tokens a question")
done("Step 6")
