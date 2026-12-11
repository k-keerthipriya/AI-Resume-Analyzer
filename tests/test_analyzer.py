import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from app import extract_skills, calculate_match


def test_extract_skills():
    skills = extract_skills(
        "I use Python, SQL and machine learning."
    )

    assert "python" in skills
    assert "sql" in skills
    assert "machine learning" in skills


def test_extract_skills_returns_empty_for_unknown_text():
    skills = extract_skills("I enjoy reading books.")

    assert skills == []


def test_match_score_is_valid():
    score = calculate_match(
        "python developer sql",
        "python sql developer"
    )

    assert 0 <= score <= 100


def test_identical_text_returns_100():
    score = calculate_match(
        "python developer",
        "python developer"
    )

    assert score == 100


def test_empty_text_returns_zero():
    assert calculate_match("", "python developer") == 0


def test_no_matching_words_returns_zero():
    score = calculate_match(
        "cooking gardening",
        "python developer"
    )

    assert score == 0
