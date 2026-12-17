# Session 4 · Your own resource, and the right service for the job

You meet the Azure resource made for you, check the course talks to it, compare Azure Translator with the language model, and have the model read a photo.

| File | What it is |
|---|---|
| `deck.pptx` | The concept deck |
| `lesson.ipynb` | The notebook: eight steps from your own resource to reading your own photo |
| `data/receipt_photo.jpg` | A phone photo of a till receipt from Larkfield Home, the fictional retailer |

## Key concepts

1. Subscription, resource group, resource and deployment
2. Regions and quota
3. Cost and budgets
4. The Azure AI service menu: which service fits which input
5. Images as input to a language model

Python you use today: dictionaries as lookup tables, timing code, formatting a small report.

## Before you start

Paste the settings line from your instructor's email: in the terminal, run `python -m bootcamp setup`, paste the line and press Enter. Then run `python -m bootcamp`: the endpoint it shows carries your own resource's name. No email yet? Every step also runs on the class settings.

## Cost

A full run makes about six model calls, one of them with an image, and a few Translator and Language calls: about one US cent.
