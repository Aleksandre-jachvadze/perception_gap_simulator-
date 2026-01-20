from core.metrics import perception_gap

def analyze_event(perceptions):
    scores = {p.role.name: p.score for p in perceptions}
    gap = perception_gap(scores)
    return {
        "scores": scores,
        "gap": gap
    }
