import json
from datetime import datetime, timezone

import pytest

from src.extraction import extract_weather as ew
from src.utils.config import HOURLY_VARIABLES


@pytest.fixture
def sample_response():
    """Une réponse d'API minimale et valide (2 heures de données)."""
    return {
        "hourly": {
            "time": ["2026-12-02T00:00", "2026-12-02T01:00"],
            **{variable: [10.0, 11.0] for variable in HOURLY_VARIABLES},
        }
    }


def test_add_metadata_adds_city_and_collected_at(sample_response):
    collected_at = datetime(2026, 12, 2, 14, 5, tzinfo=timezone.utc)
    result = ew.add_metadata(sample_response, "Rabat", collected_at)
    assert result["city"] == "Rabat"
    assert "collected_at" in result


def test_validate_response_accepts_valid_data(sample_response):
    ew.validate_response(sample_response, "Rabat")  # ne doit pas lever d'erreur


def test_validate_response_rejects_missing_hourly():
    with pytest.raises(ValueError):
        ew.validate_response({}, "Rabat")


def test_validate_response_rejects_missing_variable(sample_response):
    del sample_response["hourly"]["precipitation"]
    with pytest.raises(ValueError):
        ew.validate_response(sample_response, "Rabat")


def test_save_raw_creates_json_file(tmp_path, monkeypatch, sample_response):
    monkeypatch.setattr(ew, "RAW_DIR", tmp_path)
    collected_at = datetime(2026, 12, 2, 14, 5, tzinfo=timezone.utc)
    path = ew.save_raw(sample_response, "Paris", collected_at)
    assert path.name == "weather_paris_2026-12-02_14h.json"
    assert json.loads(path.read_text(encoding="utf-8")) == sample_response