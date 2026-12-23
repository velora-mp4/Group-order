MIN_PEOPLE = 2
MAX_PEOPLE = 6
MIN_TOTAL_SAR = 100


def can_create(people: int, total_sar: float) -> bool:
    return MIN_PEOPLE <= people <= MAX_PEOPLE and total_sar >= MIN_TOTAL_SAR


def order_status(total_sar: float) -> str:
    # Intentional bug for QA/Dev workflow: should be >= MIN_TOTAL_SAR
    if total_sar >= MIN_TOTAL_SAR:
        return "ready"
    return "on_hold"
