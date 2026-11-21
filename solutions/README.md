# Solutions

A working version of every step, in the same layout as the modules. Every one was run against the real
model (GPT-OSS 120B on Groq, a free key) on 21 Nov 2026, and every check passes with them in place.

**How to use them:** stuck for more than about 20 minutes, read the matching solution, close it, and retype
the idea from memory into your own step file. Copying a solution you have not re-derived puts the magic back.

To *run* a solution, copy it over your step file (each step file sits next to `given.py` in its module):

```bash
cp solutions/module1_find_the_chunks/step6_index.py module1_find_the_chunks/step6_index.py
```

Model answers vary run to run. The checks mark what must hold (the right lecture, a refusal, a logged miss),
not the exact words.
