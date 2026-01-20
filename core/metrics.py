def perception_gap(scores: dict) -> float:
    """
    scores = {"Employee": 30, "Manager": 80}
    """
    values = list(scores.values())
    if len(values) < 2:
        return 0
    return max(values) - min(values)
