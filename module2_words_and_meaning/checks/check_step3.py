"""Check step 3: closeness is multiply and add, and with length 1 it is the cosine.

No API calls.
Run from module2_words_and_meaning/:  python checks/check_step3.py
"""
from _util import done, fail, ok

from step2_embed import numbers_for
from step3_closeness import CARDS, closeness, cosine

if closeness([1, 2, 3], [4, 5, 6]) != 32:
    fail(f"closeness([1,2,3], [4,5,6]) is {closeness([1, 2, 3], [4, 5, 6])}, want 4 + 10 + 18 = 32")
if abs(cosine([3, 4], [6, 8]) - 1.0) > 1e-9 or abs(cosine([1, 0], [0, 1])) > 1e-9:
    fail("cosine of two arrows pointing the same way is 1; at right angles it is 0")
ok("closeness and cosine, by hand")

vs = [numbers_for(c) for c in CARDS]
if abs(closeness(vs[0], vs[1]) - cosine(vs[0], vs[1])) > 1e-3:
    fail("for lists of length 1, closeness and cosine should agree")
ok("with length 1, closeness is the cosine: the division does nothing")

ranked = sorted(range(1, 8), key=lambda i: closeness(vs[0], vs[i]), reverse=True)
if not {1, 2} >= set(ranked[:1]) or ranked[-1] not in (3, 4, 7):
    fail(f"unexpected order of cards: {ranked}")
ok(f"nearest to card 1: {CARDS[ranked[0]]!r}")
ok(f"farthest: {CARDS[ranked[-1]]!r}")
done("Step 3")
