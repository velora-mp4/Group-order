LIMIT_CASES = [
    ((2, 100), True),   # TC1: edge value (minimum 2 people, 100 SAR)
    ((1, 100), False),  # TC2: just past edge (1 person)
]

SPECIAL_CASES = [
    ((99,), "on_hold"),  # TC3: just below 100 SAR
    ((100,), "ready"),   # TC4: exactly at 100 SAR
]
