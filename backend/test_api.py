import json
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

from main import app

client = TestClient(app)
FIXTURE = Path(__file__).parent.parent / "frontend" / "test" / "analyse-response.json"


@pytest.fixture(autouse=True)
def fresh_rate_limit():
    app.middleware_stack = None


def analyse(names):
    return client.post("/analyse", json={"permission_list": names})


def test_response_matches_the_fixture_the_app_is_tested_against():
    response = analyse(["android.permission.CAMERA", "RECORD_AUDIO", "INTERNET"])
    assert response.json() == json.loads(FIXTURE.read_text())


def test_full_and_short_names_are_the_same_permission():
    data = analyse(["android.permission.CAMERA", "camera"]).json()
    assert data["analysis_summary"]["recognised"] == 1
    assert data["duplicate_permissions"] == ["CAMERA"]


def test_custom_permission_is_not_mistaken_for_a_platform_one():
    data = analyse(["com.example.permission.CAMERA"]).json()
    assert data["analysis_summary"]["recognised"] == 0


def test_compare_treats_both_forms_as_unchanged():
    data = client.post("/compare", json={
        "version_1_permissions": ["CAMERA"],
        "version_2_permissions": ["android.permission.CAMERA"],
    }).json()
    assert data["added_permissions"] == data["removed_permissions"] == []


@pytest.mark.parametrize("names", [["X"] * 501, ["X" * 257]])
def test_oversized_input_is_rejected(names):
    assert analyse(names).status_code == 422


def test_oversized_body_is_rejected():
    assert analyse(["X" * 200] * 500).status_code == 413


def test_rate_limit_spares_health_check():
    codes = [client.get("/").status_code for _ in range(61)]
    assert codes[-2:] == [200, 429]
    assert client.get("/health").status_code == 200
