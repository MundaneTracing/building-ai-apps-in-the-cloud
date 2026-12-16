# Session 3 · From one call to a reliable workflow

You turn last session's triage into `triage.py`, a script that takes a file of complaints, survives bad answers and errors, and reports accuracy, cost and failures.

| File | What it is |
|---|---|
| `deck.pptx` | The concept deck |
| `lesson.ipynb` | The notebook: nine steps from one raw request to a report on 500 complaints |
| `triage.py` | The script: a CSV of complaints in, a results file and a report out |
| `data/complaints_500.csv` | 500 labelled complaints, some in Spanish |
| `data/model_results_500.csv` | The model's answers for all 500. Step 8 makes it the first time it runs |

## Key concepts

1. Requests and responses
2. Status codes: what 401, 404 and 429 mean
3. JSON, and checking what comes back
4. Why results are cached
5. Notebooks against scripts

Python you use today: JSON, files, `try` / `except`, running a script from the terminal.

## Before you start

Run `python -m bootcamp` in the terminal. When it ends with `All good`, you are ready.

## Cost

A full run makes about ten model calls, a few cents at most. The 500-complaint report reads saved results and makes no calls.
