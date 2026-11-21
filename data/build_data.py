"""Rebuilds lectures.json and passages.json from the 100x-curriculum repo.

You never need to run this. It is here so you can see where the data came from:
  - the 183 passages the Retrieval Bench (Lecture 13) searches, cut from the twelve C8 notes pages
  - each lecture's "Words from this lecture" list, read from the same notes pages
  - the RAG Lab's lab-data.json (Lecture 14), copied unchanged

  python data/build_data.py ../100x-curriculum
"""
import glob
import html
import json
import re
import shutil
import sys
from pathlib import Path

SITE = "https://100x-curriculum.vercel.app"
# The arc each lecture sits in, as the curriculum sheet has it.
ARC = {n: "Arc 1: Interfaces" for n in range(1, 9)} | {n: "Arc 2: LLM primitives" for n in range(9, 13)}

root = Path(sys.argv[1])
pile = json.load(open(root / "c8/module-2/lecture-13-retrieval-augmented-generation/assets/pile.json", encoding="utf-8"))
here = Path(__file__).parent

words = {}
for path in glob.glob(str(root / "c8/module-2/lecture-*/notes.html")) + glob.glob(str(root / "c8/module-2/lecture-04-*/post-lecture/notes.html")):
    n = int(re.search(r"lecture-(\d+)", path).group(1))
    page = open(path, encoding="utf-8").read()
    words[n] = [html.unescape(re.sub(r"<[^>]+>", "", t)).strip() for t in re.findall(r"<dt[^>]*>(.*?)</dt>", page, flags=re.S)]

lectures = [
    {"number": l["n"], "title": l["title"], "arc": ARC[l["n"]], "url": SITE + l["url"], "tokens": l["tok"],
     "words": words.get(l["n"], []), "notes": l["text"]}
    for l in pile["lectures"]
]
passages = [
    {"id": c["id"], "lecture": c["l"], "section": c["title"], "url": SITE + c["url"], "tokens": c["tok"], "text": c["text"]}
    for c in pile["chunks"]
]
json.dump(lectures, open(here / "lectures.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(passages, open(here / "passages.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(f"{len(lectures)} lectures, {len(passages)} passages, {sum(l['tokens'] for l in lectures):,} tokens (pile built {pile['built']})")
shutil.copy(root / "c8/module-2/lecture-14-building-rag-apps/assets/lab-data.json", here / "lab-data.json")
print("lab-data.json copied from the RAG Lab")
