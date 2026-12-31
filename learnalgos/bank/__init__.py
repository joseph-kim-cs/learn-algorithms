"""The question bank. Add questions by appending to the lists in the sibling modules."""
from functools import lru_cache


@lru_cache(maxsize=1)
def all_questions():
    from . import bigo, completion, mcq, patterns
    return mcq.QUESTIONS + bigo.QUESTIONS + patterns.QUESTIONS + completion.QUESTIONS


def public(q):
    """The question as sent to the browser (dev-only keys such as `test` removed)."""
    return {k: v for k, v in q.items() if k != "test"}
