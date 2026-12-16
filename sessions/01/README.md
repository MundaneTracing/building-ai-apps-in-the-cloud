# Session 1 · Your first AI call

You call a language model from Python and build a summarizer that turns any long text into three bullet points.

| File | What it is |
|---|---|
| `deck.pptx` | The concept deck: the cloud, language models, APIs, prompts, tokens and cost |
| `lesson.ipynb` | The notebook: eight steps from `print` to your own summarizer |
| `data/article.txt` | A staff newsletter from Larkfield Home, the fictional retailer used throughout the course |

## Key concepts

1. The cloud: computing you rent over the internet
2. Language models: what they are and what they are not
3. APIs, endpoints and keys: how your code reaches a model
4. Prompts and responses
5. Tokens and what a call costs

Python you use today: variables, strings, f-strings, reading an error.

## Before you start

Follow **Setup** in the top-level README: open the project, then run `python -m bootcamp` in the terminal and paste the settings line from your instructor. When it ends with `All good`, you are ready.

## Cost

A full run makes five model calls: four on short texts and one on the 763-word article. At GPT-5 mini rates that comes to well under one US cent. Step 6 prints the exact cost of the article call.
