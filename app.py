from datetime import date, timedelta

from flask import Flask, render_template, request, redirect, url_for, session

from data import CARDS
from scheduler import calculate_next_review
from checker import compare_answers

app = Flask(__name__)

# Needed for Flask sessions.
app.secret_key = "frontier-scripture-demo"


START_DATE = date(2026, 9, 1)


def get_current_date():
    """Get the simulated date from the session."""

    stored_date = session.get("current_date")

    if stored_date:
        return date.fromisoformat(stored_date)

    return START_DATE


def save_current_date(current_date):
    """Save the simulated date in the session."""

    session["current_date"] = current_date.isoformat()


def initialize_cards():
    """Create initial state for all 32 cards."""

    if "cards" not in session:
        session["cards"] = {
            card["card_id"]: {
                "box": 0,
                "due_date": START_DATE.isoformat(),
            }
            for card in CARDS
        }


def get_due_cards(current_date):
    """Return cards due on or before the current date."""

    initialize_cards()

    states = session["cards"]

    due_cards = []

    for card in CARDS:
        state = states[card["card_id"]]
        due_date = date.fromisoformat(state["due_date"])

        if due_date <= current_date:
            due_cards.append(
                {
                    **card,
                    "box": state["box"],
                    "due_date": due_date,
                }
            )

    # Most overdue first.
    # Then lowest box.
    # Then reference A-Z.
    due_cards.sort(
        key=lambda card: (
            card["due_date"],
            card["box"],
            card["reference"],
        )
    )

    return due_cards[:20]
@app.route("/")
def index():
    initialize_cards()

    current_date = get_current_date()
    due_cards = get_due_cards(current_date)
    
    max_box = max(
        state["box"]
        for state in session["cards"].values()
    )

    return render_template(
        "index.html",
        current_date=current_date,
        due_count=len(due_cards),
        total_cards=len(CARDS),
        max_box=max_box,
    )


@app.route("/advance-date", methods=["POST"])
def advance_date():
    current_date = get_current_date()

    try:
        days = int(request.form.get("days", 0))
    except ValueError:
        days = 0

    current_date += timedelta(days=days)

    save_current_date(current_date)

    return redirect(url_for("index"))


def reset():
    session.clear()
    return redirect(url_for("index"))@app.route("/reset")
def reset():
    session.clear()
    return redirect(url_for("index"))
@app.route("/debug")
def debug():
    initialize_cards()
    return str(session["cards"])

@app.route("/review")
def review():
    initialize_cards()

    current_date = get_current_date()
    due_cards = get_due_cards(current_date)

    if not due_cards:
        return render_template(
            "review.html",
            card=None,
            current_date=current_date,
        )

    card = due_cards[0]

    return render_template(
        "review.html",
        card=card,
        current_date=current_date,
        result=None,
    )


@app.route("/check", methods=["POST"])
def check():
    initialize_cards()

    card_id = request.form["card_id"]
    answer = request.form.get("answer", "")

    card = next(
        card for card in CARDS
        if card["card_id"] == card_id
    )

    result = compare_answers(
        card["text"],
        answer,
        card["language"],
    )

    return render_template(
        "review.html",
        card=card,
        current_date=get_current_date(),
        result=result,
        answer=answer,
    )


@app.route("/grade", methods=["POST"])
def grade():
    initialize_cards()

    card_id = request.form["card_id"]
    grade = request.form["grade"]

    current_date = get_current_date()

    state = session["cards"][card_id]

    box = state["box"]

    new_box, next_due = calculate_next_review(
        box,
        grade,
        current_date,
    )

    state["box"] = new_box
    state["due_date"] = next_due.isoformat()

    session.modified = True

    return redirect(url_for("review"))


if __name__ == "__main__":
    app.run(debug=True)
