"""Step 1 — Chunking is a for loop.

One chunk per year, one JSON file per chunk. That is the whole technique.

Run:    python step1_chunk.py      (10 fetches — takes a minute or two)
Check:  python checks/check_step1.py
"""
import json
import os

from step0_break_it import fetch_hourly_history

os.makedirs("chunks", exist_ok=True)

# TODO: for each year 2016..2025 (inclusive):
#   1. fetch that single year with fetch_hourly_history
#      (Bengaluru is lat 12.97, lon 77.59; dates are f"{year}-01-01" to f"{year}-12-31")
#   2. write it to f"chunks/bengaluru_{year}.json" with json.dump
#   3. print the filename so you can watch progress
#
# Before you write it, answer out loud: where in this loop is the CHUNKING
# DECISION hiding? (Hint: it's in the loop header, and it was free because the
# calendar gave us a seam.)
raise NotImplementedError
