"""Check step 4: one chunk per lecture, one call per chunk, stop at the first that answers.

No API calls: the check swaps the model for a stand-in that only "knows" one lecture.
Run from module1_find_the_chunks/:  python checks/check_step4.py
"""
from _util import done, fail, ok

import step4_chunk
from given import LECTURES

if not isinstance(step4_chunk.CHUNKS, list) or len(step4_chunk.CHUNKS) != len(LECTURES):
    fail(f"CHUNKS should be a list of {len(LECTURES)} chunks, one per lecture")
for c, l in zip(step4_chunk.CHUNKS, LECTURES):
    if c.get("lecture") != l["number"] or c.get("text") != l["notes"]:
        fail(f"the chunk for Lecture {l['number']} is wrong", 'each chunk is {"lecture": l["number"], "text": l["notes"]}')
ok(f"{len(step4_chunk.CHUNKS)} chunks, one per lecture")

sent = []
knows = {"lecture": 7}     # the stand-in model can answer from this lecture's notes only


def stand_in(messages, tools=None, json_reply=False):
    prompt = messages[-1]["content"]
    sent.append(prompt)
    step4_chunk.METER["calls"] += 1
    found = knows["lecture"] and f"notes of Lecture {knows['lecture']} " in prompt
    return {"role": "assistant", "content": f"It is Lecture {knows['lecture']}." if found else step4_chunk.NOT_HERE}


step4_chunk.ask_model = stand_in
text, lecture = step4_chunk.ask_chunks("Which lecture deploys to Vercel?")
if lecture != 7:
    fail(f"ask_chunks returned lecture {lecture!r}, want 7", "return as soon as a reply does not contain NOT_HERE")
if len(sent) != 7:
    fail(f"the stand-in was called {len(sent)} times, want 7", "one call per chunk, and stop at the first answer")
ok("one call per chunk, and it stops at the first chunk that answers: 7 calls for Lecture 7")

sent.clear()
knows["lecture"] = None
text, lecture = step4_chunk.ask_chunks("Something no lecture answers")
if (text, lecture) != (None, None) or len(sent) != 12:
    fail("when no chunk answers, every chunk is tried once and ask_chunks returns (None, None)")
ok("no answer anywhere: 12 calls, then (None, None)")

print("\nAnswer out loud: with 1,000 chunks, how many calls can one question cost?")
done("Step 4")
