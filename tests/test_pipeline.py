"""
Unit and integration tests for pipeline.py
"""

from unittest.mock import patch
from pipeline import load_case, load_all_cases, run_case


def test_load_case_valid():
    case = load_case("C001")
    assert case is not None
    assert case.get("case_id") == "C001"
    assert case.get("concept") == "VLAN"


def test_load_case_invalid():
    res = load_case("C9999")
    assert "error" in res


def test_load_all_cases():
    cases = load_all_cases()
    assert isinstance(cases, list)
    assert len(cases) == 30


@patch("pipeline.diagnose_case")
def test_run_case_success(mock_diagnose):
    # Return mock Gemini JSON string
    mock_diagnose.return_value = """{
        "category": "VLAN",
        "root_cause": "Fa0/1 assigned to VLAN 10 instead of VLAN 20",
        "diagnosis": "Fa0/1 is in VLAN 10",
        "evidence_used": "show interfaces status",
        "expected": "VLAN 20",
        "actual": "VLAN 10",
        "confidence": 90,
        "verification_commands": ["show vlan brief"],
        "recommended_fix": "switchport access vlan 20",
        "uncertainty": "None",
        "expected_vlan": 20,
        "actual_vlan": 10,
        "expected_ip": null,
        "actual_ip": null,
        "interface": "Fa0/1"
    }"""

    res = run_case("C001")
    assert res["success"] is True
    assert res["case_id"] == "C001"
    assert "raw_evidence" in res
    assert "rule_result" in res
    assert "ai_result" in res
    assert res["ai_fault"] == "VLAN"
    assert res["comparison"]["agreement"] in ["YES", "NO", "UNKNOWN"]
