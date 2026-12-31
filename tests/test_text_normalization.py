import json
from pathlib import Path

import pytest

from pos_ai.features.text_normalization import normalize_text

DATA_PATH = Path(__file__).parent / "fixtures" / "text_normalization" / "cases.json"

with DATA_PATH.open(encoding="utf-8") as f:
    CASES = json.load(f)


@pytest.mark.parametrize("case", CASES)
def test_normalize_text(case):
    result = normalize_text(case["input"])
    assert result == case["expected"]


@pytest.mark.parametrize("value", [None, 123, 1.5, True, [], {}])
def test_invalid_input(value):
    with pytest.raises(TypeError):
        normalize_text(value)


def test_idempotency():
    text = "   ကိုကာကိုလာ   ၅၀၀ML"
    normalized = normalize_text(text)
    assert normalize_text(normalized) == normalized
