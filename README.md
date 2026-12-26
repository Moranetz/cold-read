# Cold Read

Paste a cold email. The page marks the words its engine reacted to and guesses how five kinds of buyer would take it: the champion, the evaluator, the economic buyer, the incumbent user and the consensus buyer.

```bash
pip install -r requirements.txt
python serve.py        # http://localhost:8000
```

It runs on your computer and needs no API key.

## Don't pick an email by its score

The engine looks for words on fixed lists. In December 2026 I gave it four messages:

| Message | Champion's score |
|---|---|
| A generic "I hope this email finds you well" pitch | 60 |
| A pushy "ACT NOW" pitch | 59 |
| A careful email about the buyer's own outages | no score |
| Nonsense about a kettle and eleven bicycles | no score |

The careful email got no score because it used none of the listed words. Nobody has compared the scores with real replies, and 113 of the engine's 302 weights are guesses.

The marked words are the useful part. They show which phrases in a draft are stock sales language.

## What's here

| Path | What it does |
|---|---|
| `api/index.py` | The server and the scoring call |
| `api/index.html` | The page |
| `api/core/` | A copy of the [Persuasion-Max](https://github.com/Moranetz/Persuasion-Max) engine |
| `tests/` | Checks that it refuses to score text it can't read |

Persuasion-Max has the same tool in its `cold_read/` folder, and that's where changes happen first.
