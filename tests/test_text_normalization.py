import pytest
from pos_ai.features.text_normalization import normalize_text
import json
from pathlib import Path

DATA_PATH = (Path(__file__).parent / "fixtures" / "normalization_cases.json")


with DATA_PATH.open(encoding="utf-8") as f:
    CASES = json.load(f)

@pytest.mark.parametrize("case", CASES)
def test_normalize_text(case):
    result = normalize_text(case["input"])
    assert result == case["expected"]

def test_invalid_input():
    with pytest.raises(TypeError):
        normalize_text(None)

def test_idempotency():
    text = "   ကိုကာကိုလာ   ၅၀၀ML"
    normalized = normalize_text(text)
    assert normalize_text(normalized) == normalized



