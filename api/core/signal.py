"""What the keyword mode saw in a message, and whether that is enough to score.

The keyword mode looks for fixed word lists. A message that uses none of them
gets 0.5 on everything, so a grocery list and a careful email score the same.
"""

import re

from core import appraisal_extractor as _ax

WORD_LISTS = {
    "novelty": (_ax._NOVELTY_HIGH, _ax._NOVELTY_LOW),
    "valence": (_ax._VALENCE_POS, _ax._VALENCE_NEG),
    "goal_relevance": (_ax._GOAL_RELEVANCE_HIGH, _ax._GOAL_RELEVANCE_LOW),
    "coping_potential": (_ax._COPING_HIGH, _ax._COPING_LOW),
    "agency": (_ax._AGENCY_HIGH, _ax._AGENCY_LOW),
    "certainty": (_ax._CERTAINTY_HIGH, _ax._CERTAINTY_LOW),
    "temporal_proximity": (_ax._TEMPORAL_HIGH, _ax._TEMPORAL_LOW),
}

_YOU = re.compile(r"\b(you|your|yours|yourself)\b", re.I)


def matched_words(text):
    """{dimension: {"up": [...], "down": [...]}} for every list that matched."""
    found = {}
    for dim, (high, low) in WORD_LISTS.items():
        up, down = [], []
        for pattern, words in ((high, up), (low, down)):
            for m in pattern.finditer(text or ""):
                w = m.group(0).lower()
                if w not in words:
                    words.append(w)
        if up or down:
            found[dim] = {"up": up, "down": down}
    return found


def has_signal(text):
    """False when nothing matched beyond "you" or "your".

    Those two words alone set goal relevance to 1.0, so an insult, a finance
    note and a sales email used to come back with the same scores.
    """
    return bool(matched_words(_YOU.sub(" ", text or "")))
