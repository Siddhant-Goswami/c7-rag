"""Step 3 — Metadata filtering: the retrieval tool itself.

Filter the index on metadata, open ONLY the matching chunk files, keep only
the matching days, hand back something small. No embeddings, no vectors, no
GPU. This is the MVP rule, running.

Run:    python step3_retrieve.py
Check:  python checks/check_step3.py
"""
import json
from collections import defaultdict

INDEX = json.load(open("index.json"))


def get_weather_history(city, start_date, end_date, month=None):
    """Daily summaries for a city between two dates.

    Pass month (1-12) to keep only that month across the range,
    e.g. every August of the last ten years.
    """
    y0, y1 = int(start_date[:4]), int(end_date[:4])

    # TODO(1): THE METADATA FILTER.
    # A list comprehension over INDEX keeping entries where the city matches
    # (case-insensitive) and the entry's year is between y0 and y1 inclusive.
    hits = ...

    days = defaultdict(lambda: {"rain_mm": 0.0, "t_max": None})
    for entry in hits:  # only matching chunks are ever opened
        hours = json.load(open(entry["path"]))["hourly"]
        for ts, temp, rain in zip(
            hours["time"], hours["temperature_2m"], hours["precipitation"]
        ):
            day = ts[:10]  # "2019-08-15T13:00" -> "2019-08-15"

            # TODO(2): THE DAY FILTERS. `continue` past this reading if:
            #   - day is before start_date or after end_date
            #     (string comparison works: ISO dates sort like numbers)
            #   - a month was requested and this day's month isn't it
            #     (the month lives at day[5:7])

            # TODO(3): THE AGGREGATION. For d = days[day]:
            #   - add this hour's rain to d["rain_mm"], rounding to 1 decimal
            #     (treat a None rain reading as 0.0)
            #   - keep d["t_max"] as the max temperature seen so far
            #     (careful: it starts as None)
            raise NotImplementedError

    return [{"date": k, **v} for k, v in sorted(days.items())]


if __name__ == "__main__":
    # Run the tool BY HAND before wiring it to anything.
    result = get_weather_history("Bengaluru", "2016-01-01", "2025-12-31", month=8)
    payload = json.dumps(result)

    import tiktoken

    enc = tiktoken.get_encoding("cl100k_base")
    print(f"{len(result)} daily summaries, ~{len(enc.encode(payload)):,} tokens")
    print("first:", result[0])
    print("last: ", result[-1])
    # Expect: 310 summaries (31 August days x 10 years), roughly 12,000 tokens.
    # The 600,000-token monster from step 0 now fits with room to spare.
