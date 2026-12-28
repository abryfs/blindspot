"""Scoring.

Plain code against a sealed answer. No model judges a result here, by design.
"""


def score(mapped: list[dict], truth: list[dict]) -> dict:
    """Return hits, misses and false alarms against the sealed truth."""
    raise NotImplementedError
