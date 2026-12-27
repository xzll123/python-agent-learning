# python-agent-learning

Python practice scripts I wrote while learning to become an AI Agent developer.

## Background

I am a second-year Software Engineering student preparing for an AI Agent
internship. This repo records my Python fundamentals stage: from basic syntax
to calling APIs, error handling, and pydantic data validation.

## Contents

| Path | Topic |
|------|-------|
| `basics/day1/` | Variables, strings, print, input |
| `basics/day2/` | `if` statements, `for` / `while` loops, `range` |
| `basics/day3/` | Functions, parameters, return values, `filter` / `sorted` helpers |
| `basics/day4/` | Lists and dictionaries, list-of-dicts data processing |
| `basics/day5/` | File I/O, modules and packages, `lambda`, `sorted`, list comprehension |
| `basics/day6/` | JSON handling, `requests` calling public APIs (open-meteo, GitHub) |
| `basics/asc/` | `asyncio.gather` concurrency demo, `pydantic` model validation |
| `basics/leiyuduix/` | Classes, inheritance, closures, decorators |

## What the scripts do

- **`basics/day3/practise.py`** — filter a list of job dicts by city and skill,
  compute average salary, print ranked results.
- **`basics/day6/requests_practice.py`** — call the open-meteo weather API for Nanjing
  and print temperature and wind speed.
- **`basics/day6/git_hub.py`** — search GitHub repositories via API, print name and
  star count; wrap the request in `try/except` with `raise_for_status()`.
- **`basics/asc/async_practice.py`** — run three 2-second tasks concurrently with
  `asyncio.gather` (about 2 seconds total instead of 6).
- **`basics/asc/pydantic_demo.py`** — define a `Job` model, show that `"300"` is
  coerced to `int 300`, and catch `ValidationError` for invalid input.

## How to run

```bash
pip install requests pydantic
python day6/requests_practice.py
```

Python 3.10+
