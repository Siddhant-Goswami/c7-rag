"""Check step 3: you found the line, you can predict when you cross it, and you read the refusal.

Sends one request so big that Groq refuses it before the model reads a word. It costs nothing.
Run from module1_find_the_chunks/:  python checks/check_step3.py
"""
from _util import done, fail, ok

from given import Q2, count_tokens
from step3_paste_it_all import ALL_NOTES, WINDOW, copies_to_cross, paste

if WINDOW != 131_072:
    if 120_000 <= WINDOW <= 131_072:
        fail(f"WINDOW is {WINDOW:,}: close. Groq's model page gives the exact number.", "console.groq.com/docs/models")
    fail(f"WINDOW is {WINDOW:,}", "look it up: console.groq.com/docs/models, GPT-OSS 120B, context window")
ok("the window: 131,072 tokens (about 128,000)")

for tokens, want in [(30_000, 5), (2_847, 47), (65_536, 3), (200_000, 1)]:
    got = copies_to_cross(tokens, WINDOW)
    if got != want:
        fail(f"copies_to_cross({tokens:,}, {WINDOW:,}) returned {got}, want {want}",
             "the fewest copies whose total is MORE than the window (exactly equal still fits)")
ok("copies_to_cross is right, including the edge where it fits exactly")

n = count_tokens(ALL_NOTES)
k = copies_to_cross(n, WINDOW)
print(f"Sending {k} copies of the notes, about {n * k:,} tokens (live, refused before the model reads it)...")
result = paste(k, Q2)
if not result.startswith("REFUSED"):
    fail(f"paste({k}, Q2) did not come back refused: {result[:200]!r}",
         'catch Refused and return f"REFUSED, HTTP {e.status}: {e.message}"')
if "HTTP 400" not in result:
    fail(f"refused, but not with a 400: {result[:200]}")
ok("HTTP 400: over the window, the request fails before the model reads a word")

print("\nAnswer out loud: pasting ONE copy came back 413 on a free key. What limit was that,")
print("and why would a paid key have answered it?")
done("Step 3")
