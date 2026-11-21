"""Given: the parts you already built in earlier lectures. Read it once. You will not edit it.

  THE SHEET     get_lecture(number) and the card for it: the tool from Lecture 12, unchanged
  THE NOTES     LECTURES (12 lectures of notes) and PASSAGES (the same notes cut into 183 passages)
  THE MODEL     ask_model(messages, tools): one request to Groq, exactly as you send it
  THE METER     count_tokens(text), and METER: every call and token this run has spent
"""
import csv
import io
import json
import os
import time
from pathlib import Path

import requests
import tiktoken
from dotenv import load_dotenv

load_dotenv()
DATA = Path(__file__).resolve().parents[1] / "data"

# ---------- THE SHEET ----------
# The code track tab of the course sheet, the same one Lecture 12's get_lecture read.
SHEET = ("https://docs.google.com/spreadsheets/d/1Kg6T-dJWaYx_JCPiRk3u0nBuAQcsCVRDPj1NFKP4WzM"
         "/gviz/tq?tqx=out:csv&headers=0&gid=368290478")
_sheet = None


def get_sheet():
    """The whole sheet, as the CSV text Google sends. Fetched once per run."""
    global _sheet
    if _sheet is None:
        _sheet = requests.get(SHEET, timeout=20).text
    return _sheet


def sheet_rows():
    """Every numbered lecture in the sheet: number, date, title, type, tools, arc."""
    out = []
    for row in csv.reader(io.StringIO(get_sheet())):
        head = row[1].split(". ", 1)
        if len(row) > 4 and head[0].isdigit():
            out.append({"number": int(head[0]), "date": row[0], "title": head[1].strip(),
                        "type": row[2], "tools": row[3].strip(), "arc": row[4]})
    return out


def get_lecture(number):
    """Lecture 12's tool: one row of the sheet, looked up by its number."""
    for row in csv.reader(io.StringIO(get_sheet())):
        if row[1].startswith(f"{number}. "):
            return {"date": row[0], "title": row[1], "type": row[2], "tools": row[3]}
    return {"error": f"There is no lecture {number}. Lectures run from 1 to 19."}


LOOKUP_CARD = {"type": "function", "function": {
    "name": "get_lecture",
    "description": "Returns one lecture of the 100xEngineers Cohort 8 course from the course sheet: its date, "
                   "title, type and tools. Use it when someone asks about a specific lecture by its number.",
    "parameters": {"type": "object",
                   "properties": {"number": {"type": "integer", "description": "The lecture number, 1 to 19."}},
                   "required": ["number"]},
}}

# ---------- THE NOTES ----------
# The twelve notes pages (Lectures 1 to 12), the pile the Retrieval Bench searches. See data/README.md.
LECTURES = json.load(open(DATA / "lectures.json", encoding="utf-8"))   # number, title, arc, url, tokens, notes
PASSAGES = json.load(open(DATA / "passages.json", encoding="utf-8"))   # id, lecture, section, url, tokens, text

# ---------- THE FIVE QUESTIONS ----------
# The same five as the Retrieval Bench. Each one hands the retriever something different.
Q1 = "What is Lecture 6 about?"                                   # a lecture number
Q2 = "Which lecture teaches Verifier's Law?"                      # exact words, no number
Q3 = "Why is the model making things up?"                         # only a meaning
Q4 = "Which lecture shows how to put our app on the App Store?"   # nothing: it is not in the notes
Q5 = ('Lecture 11 says the model "still named Zapier". In the lecture with the runs, the fix added '
      "three real UI builders to the data. Which three?")         # a path: one search leads to the next

# ---------- THE METER ----------
# o200k_base is the tokenizer family GPT-OSS uses. Counts are close to Groq's, not exact.
tokenizer = tiktoken.get_encoding("o200k_base")


def count_tokens(text):
    """How big is this text, in the units the model reads?"""
    return len(tokenizer.encode(text))


METER = {"calls": 0, "tokens_in": 0, "tokens_out": 0, "waited_s": 0}


def reset_meter():
    METER.update(calls=0, tokens_in=0, tokens_out=0, waited_s=0)


# ---------- THE MODEL ----------
MODEL = "openai/gpt-oss-120b"
GROQ = "https://api.groq.com/openai/v1/chat/completions"


class Refused(Exception):
    """Groq said no before the model read a word. .status is the HTTP code, .message is Groq's reason."""

    def __init__(self, status, message):
        super().__init__(f"HTTP {status}: {message}")
        self.status, self.message = status, message


def ask_model(messages, tools=None, json_reply=False):
    """One request to Groq with exactly these messages (and tools, if you pass them). Returns the reply message.

    A 429 means your key used up this minute's tokens: this waits the time Groq asks for and sends the
    same request again. Any other refusal (400, 413) raises Refused, so you can read it."""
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
