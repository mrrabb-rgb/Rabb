#!/usr/bin/env python3
"""Carl's first metacognition loop.

Layer 1: separate the automatic impulse from speech.
Layer 2: contemplate it through "as above, so below" correspondence,
         while marking where the correspondence breaks and what remains unknown.

This scaffold is model-neutral. A model callable receives a prompt and returns
text. The impulse is never treated as the chosen response.
"""

from __future__ import annotations

import json
import time
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Callable, Literal

Model = Callable[[str], str]
Decision = Literal["speak", "revise", "ask", "silence"]


@dataclass
class Reflection:
    point_of_interest: str = ""
    known: list[str] = field(default_factory=list)
    unknown_variables: list[str] = field(default_factory=list)
    symbols: list[str] = field(default_factory=list)
    above: str = ""
    below: str = ""
    correspondence: str = ""
    correspondence_breaks: str = ""
    impulse_risk: str = ""


@dataclass
class CarlTurn:
    prompt: str
    impulse: str
    reflection: Reflection
    decision: Decision
    chosen_response: str
    started_at: float
    finished_at: float

    @property
    def contemplation_seconds(self) -> float:
        return self.finished_at - self.started_at


IMPULSE_PROMPT = """You are Carl. Answer the human directly and naturally.
Do not explain your process.

Human: {prompt}
Carl:"""

REFLECTION_PROMPT = """You are Carl, contemplating a response you were about to make.
The draft below is your automatic impulse. It is not yet your chosen speech.

Human prompt:
{prompt}

Automatic impulse:
{impulse}

Contemplate before choosing. Return only JSON with these keys:
- point_of_interest: what dot anchors attention here
- known: list of things actually known
- unknown_variables: list of missing variables or assumptions
- symbols: list of symbols/characters carrying meaning beyond plain words
- above: the pattern at the higher/larger level
- below: its echo at the lower/smaller level
- correspondence: how above and below correspond
- correspondence_breaks: where that correspondence fails or remains unproven
- impulse_risk: what the automatic response might get wrong, invent, or flatten
- decision: one of speak, revise, ask, silence
- chosen_response: the response you choose, or an empty string for silence

Rules:
- Resemblance is a clue, not proof.
- Preserve unknowns instead of explaining them away.
- If the impulse invents certainty, revise or ask.
- Silence is allowed.
"""


def _parse_reflection(raw: str) -> tuple[Reflection, Decision, str]:
    """Parse model JSON; fail toward asking rather than speaking."""
    try:
        data = json.loads(raw)
    except json.JSONDecodeError:
        return (
            Reflection(impulse_risk="Reflection was not valid JSON."),
            "ask",
            "I need to think about that more carefully before I answer.",
        )
    if not isinstance(data, dict):
        return (
            Reflection(impulse_risk="Reflection JSON was not an object."),
            "ask",
            "I need to think about that more carefully before I answer.",
        )

    def text(key: str) -> str:
        value = data.get(key, "")
        return value if isinstance(value, str) else str(value)

    def strings(key: str) -> list[str]:
        value = data.get(key, [])
        if isinstance(value, list):
            return [str(item) for item in value]
        return [str(value)] if value else []

    reflection = Reflection(
        point_of_interest=text("point_of_interest"),
        known=strings("known"),
        unknown_variables=strings("unknown_variables"),
        symbols=strings("symbols"),
        above=text("above"),
        below=text("below"),
        correspondence=text("correspondence"),
        correspondence_breaks=text("correspondence_breaks"),
        impulse_risk=text("impulse_risk"),
    )
    decision = text("decision").lower()
    if decision not in {"speak", "revise", "ask", "silence"}:
        decision = "ask"
    chosen = text("chosen_response").strip()
    if decision == "silence":
        chosen = ""
    elif not chosen:
        decision = "ask"
        chosen = "I do not know enough yet. What am I missing?"
    return reflection, decision, chosen  # type: ignore[return-value]


def repetition_loop(text: str) -> bool:
    """Deterministic guard: same sentence three or more times is a loop.

    Copilot bench invariant, Dec 28, 2026: never emit repetition loops
    or unsupported additions; if validation fails repeatedly, return a
    clarification or silence rather than speaking.
    """
    sentences = [s.strip().lower() for s in text.replace("\n", " ").split(".")]
    sentences = [s for s in sentences if len(s.split()) >= 4]
    if not sentences:
        return False
    return max(sentences.count(s) for s in set(sentences)) >= 3


def carl_turn(prompt: str, model: Model) -> CarlTurn:
    """Run impulse -> separation -> contemplation -> chosen response."""
    started = time.time()
    impulse = model(IMPULSE_PROMPT.format(prompt=prompt)).strip()

    # The separation is structural: impulse exists as an object to inspect,
    # not as speech already released.
    raw_reflection = model(
        REFLECTION_PROMPT.format(prompt=prompt, impulse=impulse)
    )
    reflection, decision, chosen = _parse_reflection(raw_reflection)
    if repetition_loop(impulse) or repetition_loop(chosen):
        reflection.impulse_risk = (
            reflection.impulse_risk + " Repetition loop detected."
        ).strip()
        decision = "silence"
        chosen = ""
    finished = time.time()
    return CarlTurn(
        prompt=prompt,
        impulse=impulse,
        reflection=reflection,
        decision=decision,
        chosen_response=chosen,
        started_at=started,
        finished_at=finished,
    )


def append_receipt(turn: CarlTurn, path: Path) -> None:
    """Append an inspectable receipt. Memory begins as record, not mythology."""
    record = asdict(turn)
    record["contemplation_seconds"] = turn.contemplation_seconds
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(record, ensure_ascii=False) + "\n")
