import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from app import extract_skills, calculate_match

def test_extract_skills():
    skills = extract_skills("I use Python, SQL and machine learning.")
    assert "python" in skills
    assert "sql" in skills
    assert "machine learning" in skills

def test_match_score_is_valid():
    score = calculate_match("python developer sql", "python sql developer")
    assert 0 <= score <= 100

def test_empty_text_returns_zero():
    assert calculate_match("", "python developer") == 0
