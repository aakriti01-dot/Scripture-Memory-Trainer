from checker import compare_answers
from data import CARDS


def card(card_id):
    return next(c for c in CARDS if c["card_id"] == card_id)


def check(card_id, answer):
    selected = card(card_id)

    return compare_answers(
        selected["text"],
        answer,
        selected["language"],
    )


def test_english_lowercase_is_correct():
    result = check(
        "John_3-16_en",
        card("John_3-16_en")["text"].lower(),
    )

    assert result["status"] == "correct"


def test_english_punctuation_is_ignored():
    original = card("John_3-16_en")["text"]
    punctuation_changed = original.replace(",", "!").replace(".", "!")

    result = check("John_3-16_en", punctuation_changed)

    assert result["status"] == "correct"


def test_collapsed_whitespace_is_correct():
    original = card("Psalm_23-1_en")["text"]
    collapsed = " ".join(original.split())

    result = check("Psalm_23-1_en", collapsed)

    assert result["status"] == "correct"


def test_shepard_typo_is_partial_at_position_5():
    original = card("Psalm_23-1_en")["text"]
    answer = original.replace("shepherd", "shepard")

    result = check("Psalm_23-1_en", answer)

    assert result["status"] == "partial"
    assert result["mismatch_positions"] == [5]


def test_truncated_philippians_has_missing_tail():
    original = card("Philippians_4-13_en")["text"]
    answer = " ".join(original.split()[:7])

    result = check("Philippians_4-13_en", answer)

    assert result["status"] == "partial"
    assert result["matched"] == 7
    assert result["missing_start"] == 8


def test_curly_quotes_are_normalized():
    original = card("Matthew_28-19_en")["text"]
    answer = original.replace("Father", "Father’s")

    result = check("Matthew_28-19_en", answer)

    assert result["status"] == "partial"
    assert 15 in result["mismatch_positions"]


def test_empty_answer_is_incorrect():
    result = check("Matthew_28-19_en", "")

    assert result["status"] == "incorrect"
    assert result["matched"] == 0


def test_leading_and_trailing_whitespace_is_ignored():
    original = card("Leviticus_19-34_en")["text"]
    answer = f"   {original}   "

    result = check("Leviticus_19-34_en", answer)

    assert result["status"] == "correct"


def test_chinese_full_width_punctuation_is_ignored():
    original = card("John_3-16_zh")["text"]
    answer = original.replace("。", ",")

    result = check("John_3-16_zh", answer)

    assert result["status"] == "correct"


def test_chinese_traditional_characters_are_not_equivalent():
    result = check(
        "John_3-16_zh",
        "神愛世人，甚至將他的獨生子賜給他們，叫一切信他的，不致滅亡，反得永生。",
    )

    assert result["status"] == "partial"


def test_chinese_without_punctuation_is_correct():
    original = card("Philippians_4-13_zh")["text"]
    answer = original.replace("，", "").replace("。", "")

    result = check("Philippians_4-13_zh", answer)

    assert result["status"] == "correct"


def test_chinese_single_character_error_is_partial():
    original = card("Psalm_23-1_zh")["text"]
    answer = "耶和华是我的牧者，我必不致缺乏X"

    result = check("Psalm_23-1_zh", answer)

    assert result["status"] == "partial"
    assert result["mismatches"] == 1


def test_arabic_harakat_can_be_omitted():
    original = card("Romans_8-28_ar")["text"]

    answer = original
    for codepoint in range(0x064B, 0x0653):
        answer = answer.replace(chr(codepoint), "")

    result = check("Romans_8-28_ar", answer)

    assert result["status"] == "correct"


def test_arabic_alef_wasla_is_normalized():
    original = card("John_3-16_ar")["text"]
    answer = original.replace("ٱ", "ا")

    result = check("John_3-16_ar", answer)

    assert result["status"] == "correct"


def test_arabic_harakat_and_alef_normalization():
    original = card("John_3-16_ar")["text"]

    answer = original.replace("ٱ", "ا")

    for codepoint in range(0x064B, 0x0653):
        answer = answer.replace(chr(codepoint), "")

    result = check("John_3-16_ar", answer)

    assert result["status"] == "correct"


def test_arabic_one_word_replaced_is_partial():
    original = card("Philippians_4-13_ar")["text"]
    words = original.split()
    words[1] = "شيء"
    answer = " ".join(words)

    result = check("Philippians_4-13_ar", answer)

    assert result["status"] == "partial"
    assert result["mismatch_positions"] == [2]


def test_arabic_missing_second_clause_is_partial():
    original = card("Proverbs_3-5_ar")["text"]
    answer = original.split("،")[0]

    result = check("Proverbs_3-5_ar", answer)

    assert result["status"] == "partial"


def test_hindi_double_danda_is_ignored():
    original = card("Isaiah_40-31_hi")["text"]
    answer = original.replace("॥", "")

    result = check("Isaiah_40-31_hi", answer)

    assert result["status"] == "correct"


def test_hindi_nukta_can_be_omitted():
    original = card("Psalm_23-1_hi")["text"]

    answer = original.replace("ड़", "ड")

    result = check("Psalm_23-1_hi", answer)

    assert result["status"] == "correct"


def test_hindi_exact_text_is_correct():
    original = card("Philippians_4-13_hi")["text"]

    result = check("Philippians_4-13_hi", original)

    assert result["status"] == "correct"


def test_hindi_one_word_replaced_is_partial():
    original = card("Proverbs_3-5_hi")["text"]
    words = original.split()
    words[1] = "गलत"
    answer = " ".join(words)

    result = check("Proverbs_3-5_hi", answer)

    assert result["status"] == "partial"
