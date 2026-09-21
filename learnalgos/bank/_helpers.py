"""Constructors for the four question types.

Text fields may use a tiny markup: blank line = new paragraph, `code` = inline code,
**bold**, and ``` fences for code blocks (open the fence on its own line).
"""
import random
import textwrap


def _d(s):
    return textwrap.dedent(s).strip("\n") if s else None


def mcq(qid, topic, prompt, correct, wrong, explanation, code=None):
    """Multiple choice. Choices are shuffled deterministically per question id."""
    choices = [correct] + list(wrong)
    random.Random(qid).shuffle(choices)
    return {"id": qid, "type": "mcq", "topic": topic, "prompt": _d(prompt), "code": _d(code),
            "choices": choices, "answer": choices.index(correct), "explanation": _d(explanation)}


def bigo(qid, topic, prompt, code, choices, correct, explanation):
    """Big-O question. `choices` keeps the order given (usually fastest to slowest)."""
    return {"id": qid, "type": "bigo", "topic": topic, "prompt": _d(prompt), "code": _d(code),
            "choices": list(choices), "answer": list(choices).index(correct),
            "explanation": _d(explanation)}


def card(qid, topic, front, back, explanation):
    """Flash card: `back` is the crisp answer, `explanation` the detail worth reading."""
    return {"id": qid, "type": "flashcard", "topic": topic, "front": _d(front),
            "back": _d(back), "explanation": _d(explanation)}


def fill(qid, topic, prompt, code, blanks, explanation, test):
    """Fill-in-the-blank code (Python). Mark blanks ___1___, ___2___, ...

    `blanks` maps blank number -> list of accepted answers (whitespace is ignored when
    grading). `test` is dev-only: it is run against the completed code by the test
    suite so every answer key is proven to work.
    """
    code = _d(code)
    solution = code
    norm = {}
    for n, answers in blanks.items():
        answers = [answers] if isinstance(answers, str) else list(answers)
        norm[str(n)] = {"answers": answers}
        solution = solution.replace("___%d___" % n, answers[0])
    return {"id": qid, "type": "fill", "topic": topic, "prompt": _d(prompt), "code": code,
            "blanks": norm, "solution": solution, "explanation": _d(explanation),
            "test": _d(test)}
