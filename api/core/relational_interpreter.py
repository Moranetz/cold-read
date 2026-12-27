from __future__ import annotations
"""
Reader interpretation: the model's numbers in plain English
===============================================================
Explains what the model's guess about a reader would mean for a line of
copy. It never writes copy to send. The model hasn't been tested on real
sales, so these are descriptions of its guess.
"""

from dataclasses import dataclass, asdict
from typing import Optional

from core.appraisal_extractor import AppraisalScores
from core.circuit_predictor import BehavioralPrediction, CircuitActivations


@dataclass
class RelationalInterpretation:
    """The model's guess, explained to the person writing the copy."""

    pattern_label: str
    confidence: str
    signal_present: str
    plain_english_inference: str
    clean_internal_translation: str
    what_this_does_not_prove: str
    guardedness_read: str
    pressure_read: str
    congruence_read: str
    distancing_read: str
    ambiguity_read: str
    next_move: str
    autonomy_protection: str
    tactical_empathy: str
    calibrated_question_posture: str
    response_style: str
    user_only: bool = True
    suggested_outbound_text: Optional[str] = None

    def to_dict(self) -> dict:
        return asdict(self)


class RelationalInterpreter:
    """Turn the model's numbers into short notes about the copy."""

    def interpret(
        self,
        stimulus: str,
        appraisal: AppraisalScores,
        circuits: CircuitActivations,
        prediction: BehavioralPrediction,
    ) -> RelationalInterpretation:
        pattern_label = self._pattern_label(appraisal, circuits, prediction)
        confidence = self._confidence(circuits)
        signal_present = self._signal_present(pattern_label, appraisal, circuits, prediction)
        plain = self._plain_english(pattern_label, appraisal, prediction)
        translation = self._clean_translation(pattern_label, prediction)
        not_prove = self._what_this_does_not_prove(pattern_label)
        guardedness = self._guardedness_read(appraisal, prediction)
        pressure = self._pressure_read(appraisal, prediction)
        congruence = self._congruence_read(circuits, prediction)
        distancing = self._distancing_read(pattern_label, prediction)
        ambiguity = self._ambiguity_read(pattern_label, appraisal, circuits)
        next_move = self._next_move(pattern_label, appraisal, prediction)
        autonomy = self._autonomy_protection(pattern_label)
        empathy = self._tactical_empathy(pattern_label, appraisal)
        calibrated_question = self._calibrated_question_posture(pattern_label, appraisal, prediction)
        response_style = self._response_style(pattern_label, prediction)

        return RelationalInterpretation(
            pattern_label=pattern_label,
            confidence=confidence,
            signal_present=signal_present,
            plain_english_inference=plain,
            clean_internal_translation=translation,
            what_this_does_not_prove=not_prove,
            guardedness_read=guardedness,
            pressure_read=pressure,
            congruence_read=congruence,
            distancing_read=distancing,
            ambiguity_read=ambiguity,
            next_move=next_move,
            autonomy_protection=autonomy,
            tactical_empathy=empathy,
            calibrated_question_posture=calibrated_question,
            response_style=response_style,
        )

    def _signal_present(
        self,
        pattern_label: str,
        appraisal: AppraisalScores,
        circuits: CircuitActivations,
        prediction: BehavioralPrediction,
    ) -> str:
        if pattern_label == "hostile_or_trapped_dynamic":
            return "the model expects the reader to feel pushed, and to push back"
        if pattern_label == "soft_rejection_or_distancing":
            return "the model expects the reader to turn away"
        if pattern_label == "ambiguity_or_non-commitment":
            return "the model expects the reader to put it off"
        if pattern_label == "short_term_pull_low_durability":
            return "the model expects a first click more than a return visit"
        if pattern_label == "clear_alignment":
            return "the model expects the reader to go along with it"
        if circuits.conflict_level > 0.55:
            return "the words pull the reader in two directions"
        return "some of it looks relevant to the reader, but the picture is unclear"

    def _pattern_label(
        self,
        appraisal: AppraisalScores,
        circuits: CircuitActivations,
        prediction: BehavioralPrediction,
    ) -> str:
        if prediction.retaliation_probability >= 0.18 and appraisal.agency < 0.3:
            return "hostile_or_trapped_dynamic"
        if prediction.predicted_behavior == "DELAY" or circuits.dominant == "deliberation":
            return "ambiguity_or_non-commitment"
        if prediction.predicted_behavior == "REJECTION" or circuits.dominant == "avoidance":
            return "soft_rejection_or_distancing"
        if prediction.immediate_compliance > prediction.repeat_compliance + 0.12:
            return "short_term_pull_low_durability"
        if prediction.compliance_prob >= 0.55 and prediction.repeat_compliance >= 0.45:
            return "clear_alignment"
        return "mixed_signal_pattern"

    def _confidence(self, circuits: CircuitActivations) -> str:
        if circuits.conflict_level < 0.35:
            return "high"
        if circuits.conflict_level < 0.6:
            return "medium"
        return "low"

    def _plain_english(
        self,
        pattern_label: str,
        appraisal: AppraisalScores,
        prediction: BehavioralPrediction,
    ) -> str:
        if pattern_label == "ambiguity_or_non-commitment":
            return (
                "The reader may not see what to do next, or why to do it now, so "
                "they leave it for later."
            )
        if pattern_label == "soft_rejection_or_distancing":
            return (
                "Something in the wording reads as a cost or a risk, and the reader "
                "may stop there."
            )
        if pattern_label == "short_term_pull_low_durability":
            return (
                "The wording may be enough to get a try. Nothing in it gives the reader "
                "a reason to come back."
            )
        if pattern_label == "hostile_or_trapped_dynamic":
            return (
                "The wording leaves the reader little room to choose, and some readers "
                "will resent that."
            )
        if pattern_label == "clear_alignment":
            return (
                "The offer looks clear and relevant, and the reader keeps a choice."
            )
        return (
            "Parts of it look relevant to the reader, but there isn't enough here for the "
            "model to lean either way."
        )

    def _clean_translation(self, pattern_label: str, prediction: BehavioralPrediction) -> str:
        if pattern_label == "ambiguity_or_non-commitment":
            return "Expect 'maybe later' rather than yes or no."
        if pattern_label == "soft_rejection_or_distancing":
            return "Expect more people to leave than to act."
        if pattern_label == "short_term_pull_low_durability":
            return "Expect some clicks and fewer returns."
        if pattern_label == "hostile_or_trapped_dynamic":
            return "It may get a result now and cost goodwill later."
        if pattern_label == "clear_alignment":
            return "The wording and the predicted reaction point the same way."
        return "The signals don't agree enough to say."

    def _what_this_does_not_prove(self, pattern_label: str) -> str:
        if pattern_label == "clear_alignment":
            return "It does not prove that anyone will buy. Only a test with real readers can show that."
        return "It does not prove how a real reader would react. Only a test with real readers can show that."

    def _guardedness_read(
        self,
        appraisal: AppraisalScores,
        prediction: BehavioralPrediction,
    ) -> str:
        if appraisal.certainty < 0.3 or prediction.predicted_behavior == "DELAY":
            return "the reader may be wary, because the copy leaves things uncertain"
        if appraisal.certainty > 0.7 and appraisal.agency > 0.6:
            return "little reason for the reader to be wary"
        return "the reader may be a little wary"

    def _pressure_read(
        self,
        appraisal: AppraisalScores,
        prediction: BehavioralPrediction,
    ) -> str:
        if appraisal.agency < 0.3 and prediction.retaliation_probability >= 0.12:
            return "high: little room to choose, and some risk of backlash"
        if appraisal.agency < 0.45:
            return "some: the wording narrows the reader's choice"
        return "low: pressure isn't doing the work here"

    def _congruence_read(
        self,
        circuits: CircuitActivations,
        prediction: BehavioralPrediction,
    ) -> str:
        if circuits.conflict_level < 0.3 and prediction.repeat_compliance >= prediction.immediate_compliance - 0.05:
            return "the predicted first reaction and later reaction match"
        if circuits.conflict_level > 0.6:
            return "the words pull in different directions"
        return "some parts agree and others don't"

    def _distancing_read(
        self,
        pattern_label: str,
        prediction: BehavioralPrediction,
    ) -> str:
        if pattern_label == "soft_rejection_or_distancing":
            return "the reader is likely to leave without saying why"
        if prediction.predicted_behavior == "DELAY":
            return "the reader is more likely to wait than to refuse"
        return "leaving isn't the likeliest reaction"

    def _ambiguity_read(
        self,
        pattern_label: str,
        appraisal: AppraisalScores,
        circuits: CircuitActivations,
    ) -> str:
        if pattern_label == "ambiguity_or_non-commitment":
            return "high: the reader may not know what is being asked"
        if circuits.conflict_level > 0.5 or appraisal.certainty < 0.45:
            return "some: part of the offer is unclear"
        return "low: the offer is fairly clear"

    def _next_move(
        self,
        pattern_label: str,
        appraisal: AppraisalScores,
        prediction: BehavioralPrediction,
    ) -> str:
        if pattern_label == "hostile_or_trapped_dynamic":
            return "take the pressure out, and offer a smaller step or an easy way to say no"
        if pattern_label == "soft_rejection_or_distancing":
            return "find the word that sounds like a cost or a risk, and deal with it before asking for anything"
        if pattern_label == "ambiguity_or_non-commitment":
            return "make the next step smaller and concrete, and say what happens after it"
        if pattern_label == "short_term_pull_low_durability":
            return "say what the reader gets after the first try"
        if pattern_label == "clear_alignment":
            return "add one specific detail, and leave the rest alone"
        if appraisal.agency < 0.45:
            return "give the reader more room to choose"
        return "say what the offer is and who it's for, in fewer words"

    def _autonomy_protection(self, pattern_label: str) -> str:
        if pattern_label in {"hostile_or_trapped_dynamic", "ambiguity_or_non-commitment"}:
            return "make it easy to say no"
        if pattern_label == "soft_rejection_or_distancing":
            return "leave a way to come back later, without cornering the reader"
        return "keep the choice clear and optional"

    def _tactical_empathy(self, pattern_label: str, appraisal: AppraisalScores) -> str:
        if pattern_label == "hostile_or_trapped_dynamic":
            return "the reader may feel cornered, so start there"
        if pattern_label == "soft_rejection_or_distancing":
            return "name the worry the reader is likely to have"
        if appraisal.certainty < 0.35:
            return "answer the first question the reader would have"
        return "mention the reader's problem once, in their words"

    def _calibrated_question_posture(
        self,
        pattern_label: str,
        appraisal: AppraisalScores,
        prediction: BehavioralPrediction,
    ) -> str:
        if pattern_label == "hostile_or_trapped_dynamic":
            return "if the copy asks a question, make it easy to answer no"
        if pattern_label == "soft_rejection_or_distancing":
            return "ask one short question at most"
        if pattern_label == "ambiguity_or_non-commitment":
            return "ask a narrow next-step question"
        if prediction.compliance_prob >= 0.55 and appraisal.agency >= 0.6:
            return "ask for one concrete next step"
        return "ask one question instead of several"

    def _response_style(self, pattern_label: str, prediction: BehavioralPrediction) -> str:
        if pattern_label in {"ambiguity_or_non-commitment", "soft_rejection_or_distancing"}:
            return "short_and_concrete"
        if pattern_label == "hostile_or_trapped_dynamic":
            return "calm_with_easy_no"
        if pattern_label == "clear_alignment":
            return "open_and_specific"
        if pattern_label == "short_term_pull_low_durability":
            return "show_what_comes_next"
        return "plain_and_short"
