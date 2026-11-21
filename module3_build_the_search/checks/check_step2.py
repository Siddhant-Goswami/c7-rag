"""Check step 2: score_shared counts the words a question and a passage share.

No API calls.
Run from module3_build_the_search/:  python checks/check_step2.py
"""
from _util import done, fail, ok

from given import BY_ID, by_score, get_question, words
from step2_shared_words import score_shared

toy = {"text": "The lecture on Verifier's Law"}
got = score_shared("Which lecture teaches Verifier's Law?", toy)
if got != 3:
    fail(f'"Which lecture teaches Verifier\'s Law?" against "The lecture on Verifier\'s Law" scored {got!r}, want 3',
         "q & p is the set of words in both. How many are there?")
ok('"Which lecture teaches Verifier\'s Law?" shares 3 words with "The lecture on Verifier\'s Law"')
if score_shared("Deploy our app", toy) != 0:
    fail('"Deploy our app" shares no words with it, so it should score 0')
ok('"Deploy our app" shares 0')
q, p = get_question("E"), BY_ID["L7.s07.2"]
want = len(set(words(q["q"])) & set(words(p["text"])))
if score_shared(q["q"], p) != want:
    fail(f"question E against L7.s07.2 scored {score_shared(q['q'], p)!r}, want {want}")
ok(f"a real passage: question E against L7.s07.2 shares {want} words")
found = sum(any(g in by_score(score_shared, q["q"])[:3] for g in q["gold"]) for q in [get_question(c) for c in "ABCDEFGHIJ"])
ok(f"shared words finds {found} of 10 in the top 3")
done("Step 2")
