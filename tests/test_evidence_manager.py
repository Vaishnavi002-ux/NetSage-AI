"""
Unit tests for data/evidence_manager.py
"""

from data.evidence_manager import (
    list_evidence_files,
    load_raw_evidence,
    get_evidence_for_case,
    get_evidence_status,
)


def test_get_evidence_status_existing():
    meta = get_evidence_status("C001")
    assert meta["case_id"] == "C001"
    assert meta["status"] == "available"
    assert meta["file_count"] >= 1
    assert "show_vlan_brief.txt" in meta["files"] or "show_interfaces_status.txt" in meta["files"]


def test_get_evidence_status_missing():
    meta = get_evidence_status("C999")
    assert meta["case_id"] == "C999"
    assert meta["status"] == "missing"
    assert meta["file_count"] == 0
    assert meta["files"] == []


def test_load_raw_evidence():
    raw = load_raw_evidence("C001")
    assert isinstance(raw, dict)
    assert len(raw) > 0
    # C001 has show vlan brief and show interfaces status
    assert "show vlan brief" in raw or "show interfaces status" in raw


def test_get_evidence_for_case():
    evidence = get_evidence_for_case("C001")
    assert isinstance(evidence, dict)
    # Evidence parser should parse interfaces and/or vlans
    assert "interfaces" in evidence or "vlans" in evidence


def test_missing_case_graceful():
    raw = load_raw_evidence("NONEXISTENT_999")
    assert raw == {}
    evidence = get_evidence_for_case("NONEXISTENT_999")
    assert evidence == {}
