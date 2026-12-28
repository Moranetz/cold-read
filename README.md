# Cold Read

A score can punish an email for saying something it has never heard before.

Cold Read marks the words in a cold email that it recognises and guesses how five kinds of buyer would take it. I tried four messages. The one that began "I hope this email finds you well" scored 60. A pushy "ACT NOW" scored 59. A careful email about the buyer's own outages got no score, and so did some nonsense about a kettle and eleven bicycles.

The engine works from fixed lists of general persuasion words, such as "free", "quick" and "might". A fact about one company will never be on them, so the most specific email looks the same to it as gibberish. Most cold-email clichés aren't on them either.

That makes it a poor judge. Ignore the numbers and look at the highlighted words, which show you what it reacted to. If it highlights nothing, your email could be fresh, full of clichés or about a kettle. Nobody has compared its guesses with real replies.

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

The careful email got no score because it used none of the listed words, and 113 of the engine's 302 weights are guesses.

## What's here

| Path | What it does |
|---|---|
| `api/index.py` | The server and the scoring call |
| `api/index.html` | The page |
| `api/core/` | A copy of the [Persuasion-Max](https://github.com/Moranetz/Persuasion-Max) engine |
| `tests/` | Checks that it refuses to score text it can't read |

Persuasion-Max has the same tool in its `cold_read/` folder, and that's where changes happen first.
