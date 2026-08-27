import re
import unicodedata


def normalize_text(text, language):
    """
    Normalize an answer according to the Frontier Commons rules.
    """

    # Normalize curly quotes to straight equivalents.
    replacements = {
        "\u2018": "'",
        "\u2019": "'",
        "\u201c": '"',
        "\u201d": '"',
        "\uff0c": ",",
        "\uff1b": ";",
    }

    for old, new in replacements.items():
        text = text.replace(old, new)

    # Arabic-specific normalization.
    if language == "ar":
        # Remove Arabic harakat, tatweel, and superscript alef.
        text = re.sub(r"[\u064B-\u0652\u0640\u0670]", "", text)

        # Alef wasla → plain alef.
        text = text.replace("\u0671", "\u0627")

        # Alef maqsura → yeh.
        text = text.replace("\u0649", "\u064A")

    # Hindi: Devanagari nukta may be present or absent.
    if language == "hi":
        text = text.replace("\u093c", "")

    # Normalize Unicode composition.
    text = unicodedata.normalize("NFC", text)

    # Remove punctuation from every script.
    text = "".join(
        character
        for character in text
        if not unicodedata.category(character).startswith("P")
    )

    # Collapse whitespace and trim.
    text = " ".join(text.split())

    return text.casefold()


def compare_answers(expected, answer, language):
    """
    Compare a user's answer with the expected Scripture text.

    Returns a dictionary containing:
    - status: correct, partial, or incorrect
    - matched count
    - mismatch positions
    - missing positions
    - differing character count for Chinese
    """

    expected_normalized = normalize_text(expected, language)
    answer_normalized = normalize_text(answer, language)

    # Chinese has no whitespace-based word comparison.
    if language == "zh":
        expected_chars = list(expected_normalized)
        answer_chars = list(answer_normalized)

        differences = 0

        for index in range(
            min(len(expected_chars), len(answer_chars))
        ):
            if expected_chars[index] != answer_chars[index]:
                differences += 1

        # Extra or missing characters also count as differences.
        differences += abs(
            len(expected_chars) - len(answer_chars)
        )

        if differences == 0:
            status = "correct"
        elif len(answer_chars) == 0:
            status = "incorrect"
        else:
            status = "partial"

        return {
            "status": status,
            "matched": len(expected_chars) - differences,
            "mismatches": differences,
            "missing": max(0, len(expected_chars) - len(answer_chars)),
        }

    # English, Arabic and Hindi use word-by-word comparison.
    expected_words = expected_normalized.split()
    answer_words = answer_normalized.split()

    mismatch_positions = []

    for index in range(
        min(len(expected_words), len(answer_words))
    ):
        if expected_words[index] != answer_words[index]:
            mismatch_positions.append(index + 1)

    # Missing tail of the expected answer.
    missing_start = None

    if len(answer_words) < len(expected_words):
        missing_start = len(answer_words) + 1

    matched = sum(
        1
        for index in range(min(len(expected_words), len(answer_words)))
        if expected_words[index] == answer_words[index]
    )

    # Extra words mean the answer isn't an exact match.
    extra_words = max(0, len(answer_words) - len(expected_words))

    if (
        matched == len(expected_words)
        and not extra_words
        and len(answer_words) == len(expected_words)
    ):
        status = "correct"

    elif len(answer_words) == 0:
        status = "incorrect"

    else:
        status = "partial"

    return {
        "status": status,
        "matched": matched,
        "total": len(expected_words),
        "mismatch_positions": mismatch_positions,
        "missing_start": missing_start,
        "extra_words": extra_words,
    }