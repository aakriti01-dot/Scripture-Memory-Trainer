# Scripture Memory Trainer

A multilingual Scripture memorization tool built for the **Frontier Commons Innovation Fellowship — Build Lane, Option B**.

The goal of this project is to provide a small, working prototype that lets someone practice Scripture from memory every day while using a spaced-repetition system to determine when each verse should be reviewed again.

## Live Demo

**Live application:** https://scripture-memory-trainer.onrender.com

**GitHub repository:** https://github.com/aakriti01-dot/Scripture-Memory-Trainer

## Overview

The Scripture Memory Trainer supports four languages:

* English
* Mandarin Chinese (Simplified)
* Arabic
* Hindi

The application provides Scripture cards, answer checking, partial-credit feedback, spaced-repetition scheduling, and a Time Machine that allows reviewers to advance the current date without changing their computer's system clock.

The project focuses on implementing the rules in the Frontier Commons technical challenge accurately while keeping the prototype simple enough to understand and extend.

## Features

### Spaced Repetition

Each card moves through six memory boxes:

| Box   |          Interval |
| ----- | ----------------: |
| Box 0 | 0 days — same day |
| Box 1 |             1 day |
| Box 2 |            3 days |
| Box 3 |            7 days |
| Box 4 |           21 days |
| Box 5 |           60 days |

Cards can be graded as:

* **Again** — reset to Box 0
* **Hard** — remain in the same box and review after 60% of the current interval, rounded down with a minimum of 1 day
* **Good** — move up one box, capped at Box 5
* **Easy** — move up two boxes, capped at Box 5

### Review Scheduling

The trainer:

* Starts new cards in Box 0 with an immediate review date.
* Calculates the next review date from the review date and the interval produced by the grade.
* Limits daily reviews to **20 cards**.
* Prioritizes cards by:

  1. Most overdue first
  2. Lowest box
  3. Scripture reference alphabetically

### Multilingual Answer Checking

The answer checker follows the normalization rules provided in the challenge specification.

For English, Arabic, and Hindi it:

* Compares answers case-insensitively.
* Trims leading and trailing whitespace.
* Collapses repeated whitespace.
* Removes punctuation.
* Reports mismatch positions.
* Reports where a missing answer tail begins.

For Arabic it additionally supports:

* Optional omission of harakat.
* Alef wasla normalization.
* Alef maqsura normalization.
* Removal of tatweel and superscript alef.

For Hindi it supports optional Devanagari nukta.

For Chinese:

* Punctuation and whitespace are normalized according to the rules.
* Answers are compared character by character.
* Simplified and traditional Chinese are intentionally **not** treated as equivalent.
* Character differences are reported.

### Time Machine

The interface includes a Time Machine that lets the reviewer advance the application's current date by an arbitrary number of days.

This makes it possible to demonstrate the spaced-repetition schedule immediately instead of waiting days or weeks for cards to become due.

## Scripture Data

The project contains **32 cards** covering **8 Scripture references** in four languages.

The supplied challenge data is used directly rather than sourcing alternative translations. No external Scripture sourcing was required because the complete text was supplied in the challenge workbook.

The translations are:

* English — King James Version (1769)
* Chinese — Chinese Union Version (1919), simplified script
* Arabic — Smith and Van Dyck (1865), fully vocalized
* Hindi — Hindi Old Version

## Testing

The project includes automated tests for both the answer checker and the scheduling system.

Current test result:

```text
29 passed
```

Run the tests with:

```bash
pytest
```

The tests cover cases including:

* Case-insensitive English answers
* Punctuation normalization
* Whitespace normalization
* Partial word matching
* Missing answer tails
* Curly quotes
* Chinese punctuation
* Simplified/traditional Chinese distinction
* Chinese character differences
* Arabic harakat
* Arabic alef normalization
* Hindi danda normalization
* Hindi nukta handling
* Scheduler transitions between boxes
* `again`, `hard`, `good`, and `easy` grades
* Multiple consecutive reviews
* Maximum Box 5 behavior

## Tech Stack

* **Python**
* **Flask**
* **HTML**
* **CSS**
* **Tailwind CSS**
* **pytest**
* **Git / GitHub**
* **Render** for deployment

## Running Locally

Clone the repository and enter the project directory:

```bash
cd scripture-memory
```

Create a virtual environment:

```bash
python3 -m venv .venv
```

Activate it:

```bash
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the Flask application:

```bash
python app.py
```

Then open:

```text
http://127.0.0.1:5000
```

Run the test suite with:

```bash
pytest
```

## Design Decisions

I intentionally kept the interface simple and focused on the daily review experience.

I designed the visual style, layout, review flow, memory-system presentation, feedback states, and overall user experience myself. The interface is designed to make the current date, number of cards due, memory-box progression, answer feedback, and review actions easy to understand without adding unnecessary complexity.

The Time Machine was also an important design decision because the challenge requires the scheduling behavior to be demonstrable without waiting for real time to pass.

## Hardest Decision

The hardest part was deciding how much of the challenge to implement while keeping the project within the scope of a small prototype.

I prioritized the scheduling rules and multilingual answer checking because they are the core technical requirements of Option B. I chose not to build features such as user accounts, a database-backed history system, analytics, or a larger content-management interface. This kept the prototype focused on demonstrating the behavior the challenge actually asks for.

Another important decision was treating the supplied rules as the source of truth instead of making the answer checker more permissive. For example, simplified and traditional Chinese are deliberately not normalized into one another because the specification explicitly says they are not equivalent.

## Spec Discrepancy

While testing the partial-credit answer checking, I found a discrepancy in the supplied correctness table for Matthew 28:19.

The expected-answer table lists the mismatch involving **“Father's”** at position 16. However, when the supplied verse is tokenized according to the stated rule — splitting on whitespace after normalization — **“Father” appears at position 15**.

I followed the stated tokenization rule rather than hard-coding the expected position from the correctness table. This keeps the implementation consistent with the written specification and avoids introducing a special case solely to match one expected result.

## One Thing I Know Is Hacky

The current prototype stores review state in the Flask session. This is sufficient for demonstrating the application's behavior, but it would not be an appropriate persistence model for a production application with multiple users or long-term progress.

A production version would use persistent storage, likely with a database and user-specific review records.

## Time Spent

Approximately **2 hours and 15–17 minutes** of active work.

This included time spent understanding the specification, planning the implementation, designing the interface, coding, debugging, testing, and deploying the application.

I also spent some time carefully reading and interpreting the rules before implementation because I wanted to understand the expected behavior rather than simply start coding immediately.

## How I Used AI

I used AI as an iterative development partner for debugging, exploring implementation approaches, reasoning through edge cases in the scheduling and multilingual answer-checking rules, and developing test cases.

I handled the product and interface design myself, including the layout, visual style, user flow, memory-system presentation, and review feedback. I used AI when I needed help translating specific technical ideas into code, investigating unexpected behavior, or thinking through edge cases.

Throughout the project, I treated the Frontier Commons specification and correctness requirements as the source of truth. I tested and reviewed AI suggestions against those requirements and changed or rejected suggestions when they did not match the required behavior.

## Future Improvements

If I continued developing the project beyond the challenge prototype, I would consider:

* Persistent database-backed review history
* User accounts and individual progress
* Review statistics and progress history
* Better accessibility support
* More detailed learning analytics
* A larger Scripture library
* Improved production configuration and monitoring

These were intentionally left outside the current prototype so that the core challenge requirements remained the priority.
