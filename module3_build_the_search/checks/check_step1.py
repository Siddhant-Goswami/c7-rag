"""Check step 1: total_tokens adds up the tokens of every passage.

No API calls.
Run from module3_build_the_search/:  python checks/check_step1.py
"""
from _util import done, fail, ok

from given import N, passages
from step1_count import total_tokens

if total_tokens([{"tokens": 3}, {"tokens": 4}]) != 7:
    fail(f"two passages of 3 and 4 tokens gave {total_tokens([{'tokens': 3}, {'tokens': 4}])!r}, want 7",
         'loop over the passages and add each p["tokens"] to total')
ok("two passages of 3 and 4 tokens add up to 7")
want = sum(p["tokens"] for p in passages)
if total_tokens(passages) != want:
    fail(f"all {N} passages gave {total_tokens(passages)!r}, want {want:,}")
ok(f"all {N} passages: {want:,} tokens, more than three times a free key's 8,000 a minute")
done("Step 1")
