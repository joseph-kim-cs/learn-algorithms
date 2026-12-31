"""Constructors for the question types. Every question is multiple choice.

Text fields may use a tiny markup: blank line = new paragraph, `code` = inline code,
**bold**, and ``` fences for code blocks (open the fence on its own line).
"""
import random
import textwrap


def _d(s):
    return textwrap.dedent(s).strip("\n") if s else None


def _choice_question(kind, qid, topic, prompt, correct, wrong, explanation, code):
    """Choices are shuffled deterministically per question id."""
    choices = [correct] + list(wrong)
    random.Random(qid).shuffle(choices)
    return {"id": qid, "type": kind, "topic": topic, "prompt": _d(prompt), "code": _d(code),
            "choices": choices, "answer": choices.index(correct), "explanation": _d(explanation)}


def mcq(qid, topic, prompt, correct, wrong, explanation, code=None):
    """A concept question."""
    return _choice_question("mcq", qid, topic, prompt, correct, wrong, explanation, code)


def bigo(qid, topic, prompt, code, choices, correct, explanation):
    """Big-O question. `choices` keeps the order given (usually fastest to slowest)."""
    return {"id": qid, "type": "bigo", "topic": topic, "prompt": _d(prompt), "code": _d(code),
            "choices": list(choices), "answer": list(choices).index(correct),
            "explanation": _d(explanation)}


def complete(qid, topic, prompt, code, correct, wrong, explanation, test):
    """Pick the Python that fills the `____` in `code`. `test` is dev-only."""
    quoted = lambda s: "`%s`" % s
    q = _choice_question("code", qid, topic, prompt, quoted(correct), [quoted(w) for w in wrong],
                         explanation, code)
    q["test"] = _d(test)
    return q
