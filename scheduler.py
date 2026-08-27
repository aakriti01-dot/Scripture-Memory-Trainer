from datetime import date, timedelta


INTERVALS = {
    0: 0,
    1: 1,
    2: 3,
    3: 7,
    4: 21,
    5: 60,
}


def calculate_next_review(box, grade, review_date):
    """
    Calculate the next box and due date after a review.

    Returns:
        (new_box, next_due_date)
    """

    if grade == "again":
        new_box = 0
        days = 0

    elif grade == "hard":
        new_box = box

        # 60% of the current box interval,
        # rounded down, with a minimum of 1 day.
        days = max(1, int(INTERVALS[box] * 0.6))

    elif grade == "good":
        new_box = min(5, box + 1)
        days = INTERVALS[new_box]

    elif grade == "easy":
        new_box = min(5, box + 2)
        days = INTERVALS[new_box]

    else:
        raise ValueError("Invalid grade")

    next_due_date = review_date + timedelta(days=days)

    return new_box, next_due_date
