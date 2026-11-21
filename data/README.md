# The data

| File | What | Size |
|---|---|---|
| `lectures.json` | The notes of Lectures 1 to 12, one entry per lecture: `number`, `title`, `arc`, `url`, `tokens`, `words`, `notes` | 12 lectures, 29,982 tokens |
| `passages.json` | The same notes cut into passages: `id`, `lecture`, `section`, `url`, `tokens`, `text` | 183 passages |
| `lab-data.json` | The RAG Lab's file (Lecture 14), copied unchanged: the same 183 passages (`id`, `lecture`, `title`, `text`, `tokens`) with their 384 `numbers` each, and its twelve questions (A to J, X, N) with their `numbers` and `gold` passages | 183 passages, 12 questions |

- **The passages are the Retrieval Bench's pile**, unchanged: each notes section cut into passages of up to
  170 words, never mid-paragraph. Nothing (no title, no lecture name) was added to a passage's text.
- **`words`** is each lecture's "Words from this lecture" box, read from its notes page. It was written by the
  person who taught the lecture: domain knowledge, written down.
- **`arc`** is the arc the course sheet gives each lecture.
- **`tokens`** are counted with `o200k_base`, the tokenizer family GPT-OSS uses. Close to Groq's count, not exact.

The course sheet is not stored here. `get_lecture` reads it live from Google Sheets, as it did in Lecture 12.

- **The `numbers` in `lab-data.json`** were made by gte-small in the browser (`Xenova/gte-small`, built
  20 Nov 2026). Module 2 makes its own with `thenlper/gte-small` on your laptop, so its scores can differ from
  Module 3's in the third decimal place (Q3's best passage: 0.878 there, 0.869 here). The ranking is what matters.
- **`lab-data.json` passages are the bench's passages**: same ids, same text, same token counts. The lab calls
  the section `title`.

`build_data.py` rebuilds all three files from the `100x-curriculum` repo. You never need to run it.
