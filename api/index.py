"""Cold Read: paste a cold email, see which words the engine reacted to.

    python serve.py        # http://localhost:8000

The engine in core/ is a copy of Persuasion-Max's.
"""

import json
import sys
from pathlib import Path
from wsgiref.simple_server import make_server

sys.path.insert(0, str(Path(__file__).resolve().parent))

from core.appraisal_extractor import AppraisalExtractor
from core.circuit_predictor import CircuitPredictor
from core.preset_personas import get_persona
from core.signal import has_signal, matched_words

PAGE = Path(__file__).with_name("index.html")
MAX_BYTES = 20_000

BUYERS = [
    ("impulse_buyer", "The champion", "Wants it and will argue for it inside"),
    ("skeptical_researcher", "The evaluator", "Wants proof"),
    ("price_hunter", "The economic buyer", "Looks at cost first"),
    ("brand_loyalist", "The incumbent user", "Happy with what they have"),
    ("social_shopper", "The consensus buyer", "Asks who else uses it"),
]
LABELS = {
    "novelty": "surprise",
    "valence": "tone",
    "goal_relevance": "about them",
    "coping_potential": "easy to do",
    "agency": "their choice",
    "certainty": "sure of itself",
    "temporal_proximity": "soon",
}

_extract = AppraisalExtractor()
_predict = CircuitPredictor()


def score(text):
    text = (text or "").strip()
    if not text:
        return {"error": "Paste a message first."}
    words = [
        {"label": LABELS[d], **found} for d, found in matched_words(text).items()
    ]
    if not has_signal(text):
        return {"signal": "insufficient", "words": words}
    appraisal = _extract.extract_heuristic(text)
    buyers = []
    for key, name, about in BUYERS:
        p = _predict.predict(appraisal, recipient=get_persona(key))
        buyers.append({"name": name, "about": about,
                       "score": round(float(p.immediate_compliance) * 100)})
    buyers.sort(key=lambda b: -b["score"])
    return {"signal": "ok", "words": words, "buyers": buyers}


def app(environ, start_response):
    def reply(status, kind, body):
        start_response(status, [("Content-Type", kind), ("Content-Length", str(len(body)))])
        return [body]

    def as_json(status, data):
        return reply(status, "application/json", json.dumps(data).encode())

    if environ.get("PATH_INFO") != "/api/score":
        return reply("200 OK", "text/html; charset=utf-8", PAGE.read_bytes())
    if environ.get("REQUEST_METHOD") != "POST":
        return as_json("405 Method Not Allowed", {"error": "Send the message with POST."})
    try:
        size = int(environ.get("CONTENT_LENGTH") or 0)
        if size > MAX_BYTES:
            return as_json("413 Payload Too Large", {"error": "That message is too long."})
        text = json.loads(environ["wsgi.input"].read(size) or b"{}").get("text", "")
        if not isinstance(text, str):
            raise ValueError
    except (ValueError, AttributeError):
        return as_json("400 Bad Request", {"error": "Send {\"text\": \"your message\"}."})
    return as_json("200 OK", score(text))


