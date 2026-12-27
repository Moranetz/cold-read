from __future__ import annotations
"""
UX patterns: examples of wording and layout that may help or get in the way
===========================================================================
Each entry has a category, an example, the reaction the model would expect and
a plain reason.

These are opinions. None of them comes from a test, and the product examples
may be out of date. "circuit" is the model's own label for the expected
reaction (approach, avoidance or deliberation). Nobody measured a brain.
"""

from dataclasses import dataclass
from typing import Optional


@dataclass
class UXPattern:
    category: str
    outcome: str                    # "success" or "failure"
    product: str                    # specific product example
    description: str
    circuit: str                    # "approach", "avoidance", "deliberation"
    circuit_detail: str             # the reason in a few words
    appraisal_scores: dict          # estimated scores for relevant dimensions
    mechanism: str                  # the reason in a sentence or two
    somatic_marker_effect: str      # what the reader might remember


PATTERNS: list[UXPattern] = [

    # ── Novelty / Pattern Interruption ───────────────────────────────────

    UXPattern(
        category="novelty",
        outcome="failure",
        product="Generic landing page",
        description="Stock photography, 'Learn More' button, template layout",
        circuit="deliberation",
        circuit_detail="Looks like every other site",
        appraisal_scores={"novelty": 0.0, "valence": 0.4},
        mechanism="A page that looks like every other page gives the reader nothing to notice.",
        somatic_marker_effect="Probably nothing",
    ),
    UXPattern(
        category="novelty",
        outcome="success",
        product="Slack",
        description="Loading messages: 'Herding cats...', 'Reticulating splines...'",
        circuit="approach",
        circuit_detail="A small joke during a wait",
        appraisal_scores={"novelty": 0.5, "valence": 0.6},
        mechanism="A little humour can make a short wait feel lighter. It wears off once the joke is familiar.",
        somatic_marker_effect="The app has some personality",
    ),
    UXPattern(
        category="novelty",
        outcome="success",
        product="Headspace",
        description="Single onboarding question instead of feature carousel",
        circuit="approach",
        circuit_detail="Asks about the reader before showing features",
        appraisal_scores={"novelty": 0.4, "goal_relevance": 0.9},
        mechanism="People who have just said what they want can judge everything after it against that.",
        somatic_marker_effect="It asked what I wanted",
    ),

    # ── Permission Requests ──────────────────────────────────────────────

    UXPattern(
        category="permission",
        outcome="failure",
        product="Generic iOS app",
        description="Permission dialog on app launch, 3 seconds in",
        circuit="avoidance",
        circuit_detail="Asks before giving a reason",
        appraisal_scores={"coping_potential": 0.1, "certainty": 0.1, "agency": 0.2},
        mechanism="The reader is asked for something before they know why, so no is the easy answer.",
        somatic_marker_effect="It wanted something straight away",
    ),
    UXPattern(
        category="permission",
        outcome="success",
        product="Duolingo",
        description="Delays permission request until after first XP celebration",
        circuit="approach",
        circuit_detail="Asks after something went well",
        appraisal_scores={"valence": 0.85, "goal_relevance": 0.9, "coping_potential": 0.8},
        mechanism="The request comes when the reader has just got something out of the app, so the reason is easier to see.",
        somatic_marker_effect="I said yes because it was useful",
    ),

    # ── Pricing ──────────────────────────────────────────────────────────

    UXPattern(
        category="pricing",
        outcome="failure",
        product="Generic SaaS",
        description="3-tier comparison matrix with 20 feature rows",
        circuit="deliberation",
        circuit_detail="Too much to compare",
        appraisal_scores={"certainty": 0.2, "coping_potential": 0.3},
        mechanism="Twenty rows are more than most people will compare, so many put the choice off.",
        somatic_marker_effect="The pricing page was hard work",
    ),
    UXPattern(
        category="pricing",
        outcome="success",
        product="Superhuman",
        description="One plan at one price",
        circuit="approach",
        circuit_detail="One yes or no question",
        appraisal_scores={"certainty": 0.9, "coping_potential": 0.95},
        mechanism="With one price there is nothing to compare. The reader only has to decide whether they want it.",
        somatic_marker_effect="The decision was simple",
    ),

    # ── Social Proof ─────────────────────────────────────────────────────

    UXPattern(
        category="social_proof",
        outcome="failure",
        product="Generic landing page",
        description="'Trusted by 10,000+ customers' above the fold",
        circuit="deliberation",
        circuit_detail="Answers a question nobody has asked yet",
        appraisal_scores={"goal_relevance": 0.1},
        mechanism="On arrival the reader is asking what this is. Who else uses it matters later.",
        somatic_marker_effect="Probably nothing",
    ),
    UXPattern(
        category="social_proof",
        outcome="success",
        product="Basecamp",
        description="Testimonials placed directly below pricing section",
        circuit="approach",
        circuit_detail="Arrives while the reader is deciding",
        appraisal_scores={"certainty": 0.7},
        mechanism="Other customers matter most when the reader is weighing the price, so that is where to put them.",
        somatic_marker_effect="People like me paid for it",
    ),

    # ── Error States ─────────────────────────────────────────────────────

    UXPattern(
        category="error",
        outcome="failure",
        product="Generic form",
        description="Red banner: 'Error: Invalid input'",
        circuit="avoidance",
        circuit_detail="Blames without helping",
        appraisal_scores={"goal_relevance": 0.9, "coping_potential": 0.1, "agency": 0.1, "valence": 0.15},
        mechanism="It says something is wrong without saying what, so the reader has no next step.",
        somatic_marker_effect="The form was frustrating",
    ),
    UXPattern(
        category="error",
        outcome="success",
        product="Stripe",
        description="Live validation with orange border, gentle shake, 'This doesn't look like a complete card number'",
        circuit="deliberation",
        circuit_detail="Says what is wrong and sounds fixable",
        appraisal_scores={"coping_potential": 0.7, "agency": 0.6, "valence": 0.5},
        mechanism="It names the problem and suggests it can be fixed.",
        somatic_marker_effect="A small thing to fix",
    ),

    # ── Scarcity ─────────────────────────────────────────────────────────

    UXPattern(
        category="scarcity",
        outcome="failure",
        product="Generic travel site",
        description="Countdown timer, 'Only 3 left!' and '12 people looking' on every visit",
        circuit="avoidance",
        circuit_detail="Pressure that stops being believable",
        appraisal_scores={"agency": 0.1},
        mechanism="It may work once. A reader who sees the same warning every visit has reason to stop believing it.",
        somatic_marker_effect="They were trying to rush me",
    ),
    UXPattern(
        category="scarcity",
        outcome="success",
        product="Apple",
        description="'Currently unavailable' — factual, no theatrics",
        circuit="approach",
        circuit_detail="States a fact without pushing",
        appraisal_scores={"agency": 0.8, "certainty": 0.9},
        mechanism="It says what is true and leaves the choice with the reader.",
        somatic_marker_effect="They told me straight",
    ),

    # ── Notifications ────────────────────────────────────────────────────

    UXPattern(
        category="notification",
        outcome="failure",
        product="Generic app",
        description="Content-calendar scheduled notification at 2pm Tuesday",
        circuit="approach",
        circuit_detail="Sent on a schedule, not for a reason",
        appraisal_scores={"temporal_proximity": 0.3, "valence": 0.3},
        mechanism="Nothing happened to prompt it, so the reader has no reason to open it now.",
        somatic_marker_effect="The app interrupts me",
    ),
    UXPattern(
        category="notification",
        outcome="success",
        product="Strava",
        description="Event-triggered: 'Your friend just finished a 5K'",
        circuit="approach",
        circuit_detail="Sent because something happened",
        appraisal_scores={"temporal_proximity": 0.95, "goal_relevance": 0.8, "valence": 0.8},
        mechanism="Something real happened to a person the reader knows, so it is about them and about now.",
        somatic_marker_effect="It tells me about my friends",
    ),

    # ── CTAs ─────────────────────────────────────────────────────────────

    UXPattern(
        category="cta",
        outcome="failure",
        product="Generic",
        description="'Submit' button or 'Yes, I want to 10x my revenue!'",
        circuit="deliberation",
        circuit_detail="Says nothing, or promises too much",
        appraisal_scores={"valence": 0.2, "certainty": 0.3},
        mechanism="'Submit' doesn't say what the reader gets. A promise of ten times the revenue is hard to believe.",
        somatic_marker_effect="Nothing, or doubt",
    ),
    UXPattern(
        category="cta",
        outcome="success",
        product="Notion",
        description="'Get Notion free' — 4 words",
        circuit="approach",
        circuit_detail="Says what you get and what it costs",
        appraisal_scores={"valence": 0.8, "coping_potential": 0.9, "certainty": 0.8},
        mechanism="The verb says what to do, the name says what you get and 'free' says the price.",
        somatic_marker_effect="It was free to try",
    ),

    # ── Loading States ───────────────────────────────────────────────────

    UXPattern(
        category="loading",
        outcome="failure",
        product="Generic",
        description="Spinner with no context",
        circuit="avoidance",
        circuit_detail="No sign of how long or why",
        appraisal_scores={"certainty": 0.1, "coping_potential": 0.2},
        mechanism="The reader can't tell whether it is working or stuck, and that gets worse the longer it lasts.",
        somatic_marker_effect="It hangs",
    ),
    UXPattern(
        category="loading",
        outcome="success",
        product="Slack",
        description="Witty loading messages ('Herding cats...', 'Reticulating splines...')",
        circuit="approach",
        circuit_detail="A small joke during a wait",
        appraisal_scores={"novelty": 0.5, "valence": 0.6, "certainty": 0.4},
        mechanism="The line gives the reader something to read while they wait. A real progress message may help more.",
        somatic_marker_effect="The app has some personality",
    ),
    UXPattern(
        category="loading",
        outcome="success",
        product="Generic app",
        description="A like or a saved note appears before the server confirms it",
        circuit="approach",
        circuit_detail="Shows the result at once",
        appraisal_scores={"valence": 0.8, "certainty": 0.7, "temporal_proximity": 0.9},
        mechanism="For small things that can be undone, showing the result straight away feels quick. Never do this with money: show a payment as received only once the server has it.",
        somatic_marker_effect="It felt instant",
    ),

    # ── Checkout ─────────────────────────────────────────────────────────

    UXPattern(
        category="checkout",
        outcome="failure",
        product="Generic e-commerce",
        description="Multi-page checkout (4 steps: shipping, billing, review, confirm)",
        circuit="deliberation",
        circuit_detail="Every page is another chance to leave",
        appraisal_scores={"coping_potential": 0.45, "certainty": 0.4},
        mechanism="Each step asks the reader to decide again whether to go on, and hides how much is left.",
        somatic_marker_effect="Checkout was long",
    ),
    UXPattern(
        category="checkout",
        outcome="success",
        product="Shopify",
        description="One-page checkout — everything visible on single scrollable surface",
        circuit="approach",
        circuit_detail="Everything in view",
        appraisal_scores={"coping_potential": 0.85, "certainty": 0.8, "temporal_proximity": 0.9},
        mechanism="The reader can see all of it, including the end, so there are no surprises.",
        somatic_marker_effect="Checkout was quick",
    ),

    # ── Cancellation ─────────────────────────────────────────────────────

    UXPattern(
        category="cancellation",
        outcome="failure",
        product="Generic SaaS",
        description="7-click hostile retention flow with confirmshaming",
        circuit="avoidance",
        circuit_detail="Makes leaving hard on purpose",
        appraisal_scores={"agency": 0.1, "valence": 0.1},
        mechanism="The steps help the company and cost the reader time. People who feel trapped may tell others.",
        somatic_marker_effect="They wouldn't let me leave",
    ),
    UXPattern(
        category="cancellation",
        outcome="success",
        product="Spotify",
        description="One question + clear summary of losses",
        circuit="approach",
        circuit_detail="Asks once and tells the truth",
        appraisal_scores={"agency": 0.8, "certainty": 0.8, "valence": 0.4},
        mechanism="It says what the reader would lose, lets them decide and doesn't get in the way.",
        somatic_marker_effect="They let me go politely",
    ),

    # ── Empty States ─────────────────────────────────────────────────────

    UXPattern(
        category="empty_state",
        outcome="failure",
        product="Generic search",
        description="'No results found. Try different keywords.'",
        circuit="avoidance",
        circuit_detail="A dead end",
        appraisal_scores={"goal_relevance": 0.9, "coping_potential": 0.1, "valence": 0.1},
        mechanism="The reader wanted something and got nothing, with no idea what to try.",
        somatic_marker_effect="Search doesn't work",
    ),
    UXPattern(
        category="empty_state",
        outcome="success",
        product="Pinterest",
        description="'People with similar taste love...' — always shows something",
        circuit="approach",
        circuit_detail="Offers something close",
        appraisal_scores={"valence": 0.6, "goal_relevance": 0.5, "coping_potential": 0.7},
        mechanism="When there is no exact match, something related gives the reader a next step.",
        somatic_marker_effect="There's usually something here",
    ),
]


class UXPatternLibrary:
    """Searchable list of UX patterns."""

    def __init__(self):
        self.patterns = PATTERNS

    def by_category(self, category: str) -> list[UXPattern]:
        return [p for p in self.patterns if p.category == category]

    def successes(self) -> list[UXPattern]:
        return [p for p in self.patterns if p.outcome == "success"]

    def failures(self) -> list[UXPattern]:
        return [p for p in self.patterns if p.outcome == "failure"]

    def by_circuit(self, circuit: str) -> list[UXPattern]:
        return [p for p in self.patterns if p.circuit == circuit]

    def for_weak_dimension(self, dimension: str) -> list[UXPattern]:
        """Find success patterns that score well on a given dimension.
        Use this to suggest fixes when a dimension is dragging the score down.

        Novelty is special: sweet spot is 0.3-0.6, so 'good' means in-range,
        not maxed. For all others, >= 0.7 is the threshold.
        """
        results = []
        for p in self.patterns:
            if p.outcome == "success" and dimension in p.appraisal_scores:
                score = p.appraisal_scores[dimension]
                if dimension == "novelty":
                    if 0.3 <= score <= 0.6:
                        results.append(p)
                elif score >= 0.7:
                    results.append(p)
        return results

    def categories(self) -> list[str]:
        return sorted(set(p.category for p in self.patterns))

    def search(self, query: str) -> list[UXPattern]:
        """Full-text search across all pattern fields."""
        q = query.lower()
        return [
            p for p in self.patterns
            if q in p.description.lower()
            or q in p.mechanism.lower()
            or q in p.product.lower()
            or q in p.category.lower()
        ]
