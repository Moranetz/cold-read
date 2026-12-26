"""Cold Read must refuse to score what the word lists cannot see."""

import io
import json
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "api"))

from index import app, score
from core.unified_generator import _answer_text

GOOD = "Hi Sarah, congrats on the Series B. We cut that to one dashboard. Worth 15 minutes today?"
SILENT = ["eggs milk bread", "Hello", "you you you you you",
          "Hi Sarah, your careers page lists three people doing invoice entry. We fill them in."]


def call(method, path, body=b""):
    seen = {}
    env = {"REQUEST_METHOD": method, "PATH_INFO": path,
           "CONTENT_LENGTH": str(len(body)), "wsgi.input": io.BytesIO(body)}
    out = b"".join(app(env, lambda s, h: seen.update(status=s)))
    return seen["status"][:3], out


def test_no_score_without_signal():
    for text in SILENT:
        assert score(text)["signal"] == "insufficient" and "buyers" not in score(text)


def test_scores_and_shows_words():
    r = score(GOOD)
    assert r["signal"] == "ok" and len(r["buyers"]) == 5
    assert {"label": "tone", "up": ["congrats"], "down": []} in r["words"]


def test_server():
    assert call("GET", "/")[0] == "200"
    assert call("GET", "/api/score")[0] == "405"
    assert call("POST", "/api/score", b"not json")[0] == "400"
    assert call("POST", "/api/score", b"[1]")[0] == "400"
    assert call("POST", "/api/score", b'{"text": 5}')[0] == "400"
    assert call("POST", "/api/score", b"x" * 20_001)[0] == "413"
    status, out = call("POST", "/api/score", json.dumps({"text": GOOD}).encode())
    assert status == "200" and json.loads(out)["signal"] == "ok"


def test_answer_text_skips_other_blocks():
    class B:
        def __init__(self, type, text=""):
            self.type, self.text = type, text
    class R:
        content = [B("thinking"), B("text", " hi ")]
    assert _answer_text(R) == "hi"


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print("ok", name)
