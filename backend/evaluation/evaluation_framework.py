def evaluate_answer(expected: str, actual: str) -> dict:
    score = 1.0 if expected.strip().lower() == actual.strip().lower() else 0.5
    return {
        "expected": expected,
        "actual": actual,
        "score": score
    }