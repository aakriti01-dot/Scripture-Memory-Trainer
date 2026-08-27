from datetime import date

from scheduler import calculate_next_review


START = date(2026, 9, 1)


def run_grades(grades):
    box = 0
    due = START

    for grade in grades:
        box, due = calculate_next_review(box, grade, due)

    return box, due


def test_case_1_good_good_good_good():
    box, due = run_grades(["good", "good", "good", "good"])

    assert box == 4
    assert due == date(2026, 10, 3)


def test_case_2_good_again_good_good():
    box, due = run_grades(["good", "again", "good", "good"])

    assert box == 2
    assert due == date(2026, 9, 6)


def test_case_3_easy_easy_good():
    box, due = run_grades(["easy", "easy", "good"])

    assert box == 5
    assert due == date(2026, 11, 24)


def test_case_4_good_hard_hard_good():
    box, due = run_grades(["good", "hard", "hard", "good"])

    assert box == 2
    assert due == date(2026, 9, 7)


def test_case_5_again_again_good_easy():
    box, due = run_grades(["again", "again", "good", "easy"])

    assert box == 3
    assert due == date(2026, 9, 9)


def test_case_6_easy_hard_good_easy():
    box, due = run_grades(["easy", "hard", "good", "easy"])

    assert box == 5
    assert due == date(2026, 11, 11)


def test_case_7_good_good_easy_hard_good():
    box, due = run_grades(
        ["good", "good", "easy", "hard", "good"]
    )

    assert box == 5
    assert due == date(2026, 12, 7)


def test_case_8_hard_hard_hard():
    box, due = run_grades(["hard", "hard", "hard"])

    assert box == 0
    assert due == date(2026, 9, 4)