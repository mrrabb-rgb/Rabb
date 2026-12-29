import json
import sys
import tempfile
import unittest
from pathlib import Path

_here = Path(__file__).resolve().parent
sys.path.insert(0, str(_here.parent / "src"))
sys.path.insert(0, str(_here))

from carl_reflect import append_receipt, carl_turn, repetition_loop


class CarlReflectTests(unittest.TestCase):
    def test_impulse_is_separated_and_revised(self):
        calls = []

        def model(prompt):
            calls.append(prompt)
            if len(calls) == 1:
                return "I can check with Hugging Face."
            return json.dumps(
                {
                    "point_of_interest": "Carl's limits",
                    "known": ["Carl is local"],
                    "unknown_variables": ["whether help is available"],
                    "symbols": ["Carl"],
                    "above": "A mind pauses before speech",
                    "below": "Carl pauses before output",
                    "correspondence": "Impulse becomes an object of thought",
                    "correspondence_breaks": "Simulation is not proof of consciousness",
                    "impulse_risk": "Invented internet access",
                    "decision": "revise",
                    "chosen_response": "I cannot check online. I am local.",
                }
            )

        turn = carl_turn("Can you check online?", model)
        self.assertEqual(turn.impulse, "I can check with Hugging Face.")
        self.assertEqual(turn.decision, "revise")
        self.assertEqual(turn.chosen_response, "I cannot check online. I am local.")
        self.assertIn("automatic impulse", calls[1])

    def test_bad_reflection_fails_toward_asking(self):
        answers = iter(["Certain answer.", "not json"])
        turn = carl_turn("What is unknown?", lambda prompt: next(answers))
        self.assertEqual(turn.decision, "ask")
        self.assertNotEqual(turn.chosen_response, turn.impulse)

    def test_non_object_reflection_fails_toward_asking(self):
        for raw in ("[]", "null", '"text"', "42", "true"):
            with self.subTest(raw=raw):
                answers = iter(["Certain answer.", raw])
                turn = carl_turn("What is unknown?", lambda prompt: next(answers))
                self.assertEqual(turn.decision, "ask")
                self.assertNotEqual(turn.chosen_response, turn.impulse)

    def test_repetition_loop_fails_toward_silence(self):
        loop = "Mary doesn't forget when she's excited. " * 5
        self.assertTrue(repetition_loop(loop))
        self.assertFalse(repetition_loop("Anna forgets. Mary packs lunch."))
        answers = iter(
            [
                loop,
                json.dumps({"decision": "speak", "chosen_response": loop}),
            ]
        )
        turn = carl_turn("Shorten this.", lambda prompt: next(answers))
        self.assertEqual(turn.decision, "silence")
        self.assertEqual(turn.chosen_response, "")

    def test_receipt_is_appended(self):
        answers = iter(
            [
                "Hello.",
                json.dumps(
                    {
                        "decision": "speak",
                        "chosen_response": "Hello.",
                    }
                ),
            ]
        )
        turn = carl_turn("Hi", lambda prompt: next(answers))
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "receipts.jsonl"
            append_receipt(turn, path)
            record = json.loads(path.read_text(encoding="utf-8"))
            self.assertEqual(record["impulse"], "Hello.")
            self.assertIn("contemplation_seconds", record)


if __name__ == "__main__":
    unittest.main()
