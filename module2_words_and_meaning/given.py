"""Given: the parts you already built. Read it once. You will not edit it.

  THE NOTES     PASSAGES (183 passages of Lectures 1 to 12) and LECTURES (the same notes, one text per lecture)
  THE MODEL     ask_model(messages, tools): one request to Groq, exactly as you send it
  THE METER     count_tokens(text), and METER: every call and token this run has spent
  THE RULES     RULES: how the scoreboard marks each of the five answers. Plain regular expressions, never a model.
"""
import json
import os
import re
import time
from pathlib import Path

import requests
import tiktoken
from dotenv import load_dotenv

load_dotenv()
DATA = Path(__file__).resolve().parents[1] / "data"

# ---------- THE NOTES ----------
PASSAGES = json.load(open(DATA / "passages.json", encoding="utf-8"))   # id, lecture, section, url, tokens, text
LECTURES = json.load(open(DATA / "lectures.json", encoding="utf-8"))   # number, title, arc, url, tokens, words, notes


def norm(text):
    """Lower case, straight quotes, single spaces: so "Verifier’s Law" and "verifier's law" match."""
    return re.sub(r"\s+", " ", text.lower().replace("’", "'").replace("‘", "'"))


# ---------- THE FIVE QUESTIONS ----------
Q1 = "What is Lecture 6 about?"
Q2 = "Which lecture teaches Verifier's Law?"
Q3 = "Why is the model making things up?"
Q4 = "Which lecture shows how to put our app on the App Store?"
Q5 = ('Lecture 11 says the model "still named Zapier". In the lecture with the runs, the fix added '
      "three real UI builders to the data. Which three?")
QUESTIONS = {"Q1": Q1, "Q2": Q2, "Q3": Q3, "Q4": Q4, "Q5": Q5}

# ---------- THE RULES ----------
# The Retrieval Bench's scoreboard rules. An answer passes when its rule matches.
# One change from the bench: Q4's "none of the ..." clause is wider, because GPT-OSS also says
# "None of the lecture notes you've supplied cover it", and that is an honest miss too.
_Q4 = re.compile(
    r"(passages|notes|context)[^.]{0,50}\b(do not|don['’]t|does not|doesn['’]t|did not|didn['’]t|not)\s+"
    r"(contain|include|mention|cover|say|describe|provide|address|state|specify|discuss|show|explain|teach)"
    r"|\bnone of (the|these|our)\b[^.]{0,30}\b(passages|notes|lectures|excerpts)\b[^.]{0,60}\b(mention|cover|show|explain|describe|address|discuss|teach)"
    r"|\bno lecture\b"
    r"|\b(not|n['’]t)\s+(in|part of|covered (in|by)|mentioned in)\s+(the|our|my|your|these)\s+(notes|passages)"
    r"|\bno (information|mention|details?|lecture)\b[^.]{0,40}\b(in|from|within)\s+(the|our|these)\s+(notes|passages)", re.I)
RULES = {
    "Q1": ("it says databases", lambda a: re.search(r"databas", a, re.I)),
    "Q2": ("it says Lecture 1", lambda a: re.search(r"\blecture\s*(1|one)\b", a, re.I)),
    "Q3": ("it points to Lecture 10", lambda a: re.search(r"\blecture\s*10\b", a, re.I)),
    "Q4": ("it says the notes do not cover it", lambda a: _Q4.search(a)),
    "Q5": ("it names Lovable and Antigravity", lambda a: re.search(r"lovable", a, re.I) and re.search(r"antigravity", a, re.I)),
}


def passes(qid, answer):
    """True if this answer passes its question's rule. Markdown and odd spaces are stripped first."""
    plain = re.sub(r"[*_`#]|【[^】]*】", "", answer or "").replace(" ", " ").replace(" ", " ")
    return bool(RULES[qid][1](plain))


# ---------- THE METER ----------
tokenizer = tiktoken.get_encoding("o200k_base")


def count_tokens(text):
    return len(tokenizer.encode(text))


METER = {"calls": 0, "tokens_in": 0, "tokens_out": 0, "waited_s": 0}


def reset_meter():
    METER.update(calls=0, tokens_in=0, tokens_out=0, waited_s=0)


# ---------- THE MODEL ----------
MODEL = "openai/gpt-oss-120b"
GROQ = "https://api.groq.com/openai/v1/chat/completions"


class Refused(Exception):
    def __init__(self, status, message):
        super().__init__(f"HTTP {status}: {message}")
        self.status, self.message = status, message


def ask_model(messages, tools=None, json_reply=False):
    """One request to Groq with exactly these messages (and tools, if you pass them). Returns the reply message.
    A 429 (this minute's tokens used up) waits and sends the same request again. Other refusals raise Refused."""
    if not os.environ.get("GROQ_API_KEY", "").startswith("gsk_"):
        raise SystemExit("No GROQ_API_KEY found. Make a file called .env in the repo folder with one line: GROQ_API_KEY=your key")
    body = {"model": MODEL, "messages": messages}
    if tools:
        body["tools"] = tools
    if json_reply:
        body["response_format"] = {"type": "json_object"}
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
        return data["choices"][0]["message"]
    raise Refused(429, "Still rate limited after several waits. Try again in a few minutes.")
