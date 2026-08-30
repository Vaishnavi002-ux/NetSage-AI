"""
Unit tests for responsible_ai/review_manager.py
"""

from responsible_ai.review_manager import (
    record_review,
    record_correction,
    get_review_for_case,
    load_all_reviews,
    VALID_DECISIONS
)


def test_valid_decisions_set():
    assert "Accept" in VALID_DECISIONS
    assert "Correct" in VALID_DECISIONS
    assert "Reject" in VALID_DECISIONS
    assert "Needs More Evidence" in VALID_DECISIONS


def test_record_and_get_review():
    case_id = "TEST_C001"
    ai_result = {"category": "VLAN", "root_cause": "Wrong VLAN"}
    rule_result = {"status": "FAIL"}
    comparison = {"agreement": "YES"}

    res = record_review(
        case_id=case_id,
        ai_result=ai_result,
        rule_result=rule_result,
        comparison=comparison,
        decision="Accept",
        comment="Unit test review"
    )

    assert res["success"] is True

    review = get_review_for_case(case_id)
    assert review is not None
    assert review["case_id"] == case_id
    assert review["decision"] == "Accept"
    assert review["comment"] == "Unit test review"


def test_invalid_decision():
    res = record_review(
        case_id="C001",
        ai_result={},
        rule_result={},
        comparison={},
        decision="InvalidDecision"
    )
    assert res["success"] is False
    assert "Invalid decision" in res["error"]
