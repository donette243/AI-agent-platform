def detect_anomaly(values: list[float]) -> bool:
    if not values:
        return False

    avg = sum(values) / len(values)
    for v in values:
        if v > avg * 2:
            return True
    return False


def forecast_next(values: list[float]) -> float:
    if not values:
        return 0.0
    return sum(values) / len(values)