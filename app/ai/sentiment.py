from typing import Iterable


def aggregate_sentiment(sentences: Iterable[str]) -> float:
    # placeholder: call LLM or simple rule-based scoring
    scores = [0.0 for _ in sentences]
    return sum(scores) / (len(scores) or 1)
