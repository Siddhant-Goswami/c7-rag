"""Given: the parts of rag.py you do not write. Read it once. You will not edit it.

This module is the Lecture 14 RAG Lab, as files on your laptop. The names match the lab's rag.py
(passages, questions, N, BY_ID, CODE_ONLY, words, seen_in, show, ...), so code you wrote in the lab works here.

  THE NOTES      passages: the 183 passages of Lectures 1 to 12, each with its 384 numbers (made by gte-small)
  THE QUESTIONS  questions: A to J (we know which passage answers each), X (not in the notes), N
  THE HELPERS    words(), seen_in(), by_score(), show(), scoreboard()
  THE MODEL      numbers_for(text) on your laptop, and ask_llm(prompt): one message to the LLM on Groq
"""
import json
import os
import re
import time
from collections import Counter
from pathlib import Path

import requests
from dotenv import load_dotenv

load_dotenv()
DATA = Path(__file__).resolve().parents[1] / "data"

# ---------- THE NOTES AND THE QUESTIONS ----------
# lab-data.json is the RAG Lab's own file, unchanged. See data/README.md.
_D = json.load(open(DATA / "lab-data.json", encoding="utf-8"))
passages = _D["passages"]      # each one: id, lecture, title, text, tokens, numbers (384 of them)
questions = _D["questions"]    # each one: id, q (the text), numbers (384), gold (the passages that answer it)
N = len(passages)
BY_ID = {p["id"]: p for p in passages}
CODE_ONLY = [3, 5, 12]         # the code-track lectures
GOLDEN = [q for q in questions if q["id"] in "ABCDEFGHIJ"]   # the ten scoring questions


def get_question(letter):
    """One question by its letter. get_question("B")["q"] is its text, ["numbers"] its 384 numbers, ["gold"] the passages that answer it."""
    return next(q for q in questions if q["id"] == letter)


def words(text):
    """The words of a text, lower case, in order."""
    return re.findall(r"[a-z0-9']+", text.lower().replace("’", "'"))


_SEEN = Counter(w for p in passages for w in set(words(p["text"])))


def seen_in(word):
    """How many passages contain this word."""
    return _SEEN.get(word.lower(), 0)


# ---------- THE HELPERS ----------
def by_score(score, question, pool=None):
    """Passage ids, best first, ranked by your score(question, passage)."""
    pool = passages if pool is None else pool
    return [p["id"] for p in sorted(pool, key=lambda p: score(question, p), reverse=True)]


def tokens_of(ids):
    """How many tokens these passages cost, together."""
    return sum(BY_ID[i]["tokens"] for i in ids)


def show(ids, q=None, k=3):
    """Print the first k passages of a list of ids. Give the question q to mark the passage that holds its answer."""
    for place, pid in enumerate(ids[:k], start=1):
        p = BY_ID[pid]
        mark = "   <- holds the answer" if q and pid in q["gold"] else ""
        print(f"{place}. [{pid}] Lecture {p['lecture']}: {p['title']}{mark}")


def place_of(ids, q):
    """The place of the first passage that holds q's answer in this ranking (1 is best), or None."""
    places = [ids.index(g) + 1 for g in q["gold"] if g in ids]
    return min(places) if places else None


def scoreboard(searches):
    """For each search: which of the ten questions find their passage in what it sends.

    searches is {name: a function that takes a question and returns the passage ids it sends}.
    A ranking sends its top 3, so write it as  lambda q: by_score(score_rare, q["q"])[:3]."""
    print(" " * 14 + "  " + " ".join(q["id"] for q in GOLDEN))
    totals = {}
    for name, send in searches.items():
        hits = [any(g in send(q) for g in q["gold"]) for q in GOLDEN]
        marks = " ".join(q["id"] if hit else "." for q, hit in zip(GOLDEN, hits))
        print(f"{name:<14}  {marks}   found {sum(hits)} of 10")
        totals[name] = sum(hits)
    return totals


# ---------- THE MODEL ----------
_MODEL = None


def numbers_for(text):
    """384 numbers for any text, made on your laptop by gte-small, the same model the lab used.
    The first run downloads the model once (about 70 MB). The lab ran it in your browser, so its numbers
    can differ from these in the third decimal place."""
    global _MODEL
    if _MODEL is None:
        from sentence_transformers import SentenceTransformer
        _MODEL = SentenceTransformer("thenlper/gte-small")
    return _MODEL.encode(text, normalize_embeddings=True).tolist()


MODEL = "openai/gpt-oss-120b"
GROQ = "https://api.groq.com/openai/v1/chat/completions"
METER = {"calls": 0, "tokens_in": 0, "tokens_out": 0, "waited_s": 0}


class Refused(Exception):
    """Groq said no before the model read a word. .status is the HTTP code, .message is Groq's reason."""

    def __init__(self, status, message):
        super().__init__(f"HTTP {status}: {message}")
        self.status, self.message = status, message


def ask_llm(prompt):
    """Send one message to the LLM on Groq and return its reply, as text.

    A 429 means your key used up this minute's tokens: this waits the time Groq asks for and sends the
    same request again. Any other refusal raises Refused."""
    if not os.environ.get("GROQ_API_KEY", "").startswith("gsk_"):
        raise SystemExit("No GROQ_API_KEY found. Make a file called .env in the repo folder with one line: GROQ_API_KEY=your key")
    body = {"model": MODEL, "messages": [{"role": "user", "content": prompt}]}
    for _ in range(8):
        r = requests.post(GROQ, headers={"Authorization": "Bearer " + os.environ["GROQ_API_KEY"]}, json=body, timeout=120)
        if r.status_code == 429:
            wait = min(65, float(r.headers.get("retry-after", 10)) + 1)
            print(f"    (waiting {wait:.0f} s: your key used up this minute's tokens)")
            METER["waited_s"] += wait
            time.sleep(wait)
            continue
        if r.status_code != 200:
            try:
                message = r.json()["error"]["message"]
            except Exception:
                message = r.text[:300]
            raise Refused(r.status_code, message)
        data = r.json()
        METER["calls"] += 1
        METER["tokens_in"] += data["usage"]["prompt_tokens"]
        METER["tokens_out"] += data["usage"]["completion_tokens"]
        return data["choices"][0]["message"]["content"] or ""
    raise Refused(429, "Still rate limited after several waits. Try again in a few minutes.")


# ---------- THE RULES (step 7) ----------
# How step 7 marks the LLM's two answers. Plain regular expressions, never a model.
# "Not in the notes" is the Retrieval Bench's Q4 rule, with the "none of the ..." clause widened as in
# Module 2 (GPT-OSS also says "None of the lecture notes you've supplied cover it").
_NOT_IN = re.compile(
    r"(passages|notes|context)[^.]{0,50}\b(do not|don['’]t|does not|doesn['’]t|did not|didn['’]t|not)\s+"
    r"(contain|include|mention|cover|say|describe|provide|address|state|specify|discuss|show|explain|teach)"
    r"|\bnone of (the|these|our)\b[^.]{0,30}\b(passages|notes|lectures|excerpts)\b[^.]{0,60}\b(mention|cover|show|explain|describe|address|discuss|teach)"
    r"|\bno lecture\b"
    r"|\b(not|n['’]t)\s+(in|part of|covered (in|by)|mentioned in)\s+(the|our|my|your|these)\s+(notes|passages)"
    r"|\bno (information|mention|details?|lecture)\b[^.]{0,40}\b(in|from|within)\s+(the|our|these)\s+(notes|passages)", re.I)


def _plain(answer):
    return re.sub(r"[*_`#]|【[^】]*】", "", answer or "").replace(" ", " ").replace(" ", " ")


def says_not_in_notes(answer):
    """True when the answer says the notes do not cover the question."""
    return bool(_NOT_IN.search(_plain(answer)))


def names_a_passage(answer, ids):
    """True when the answer names one of these passage ids, like [L10.s03.1]."""
    return any(i in answer for i in ids)
