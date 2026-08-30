"""
Test for ai/diagnosis.py
"""

from unittest.mock import patch
from ai.diagnosis import diagnose_case


@patch("ai.diagnosis.generate_diagnosis")
def test_diagnose_case(mock_generate):
    mock_generate.return_value = '{"category": "VLAN", "root_cause": "Wrong VLAN"}'

    case = {
        "case_id": "C001",
        "concept": "VLAN",
        "severity": "High",
        "symptom": "PC in VLAN 20 cannot communicate",
    }

    raw_response = diagnose_case(case)
    assert isinstance(raw_response, str)
    assert "VLAN" in raw_response