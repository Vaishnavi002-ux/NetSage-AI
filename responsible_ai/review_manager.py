"""
responsible_ai/review_manager.py

Human review workflow for NetSage-AI.

Responsibilities:
- Record human review decisions to review_log.csv
- Record human corrections to human_corrections.csv
- Load existing review for a case (if any)
- Never overwrite original AI output

CSV schemas
-----------

review_log.csv:
    case_id, timestamp, ai_category, rule_status,
    comparison_agreement, decision, correction, comment

human_corrections.csv:
    case_id, timestamp, ai_output, human_correction, reason
"""

import csv
import os
from datetime import datetime, timezone


# ============================================================
# FILE PATHS
# ============================================================

_RA_DIR = os.path.dirname(os.path.abspath(__file__))

REVIEW_LOG_PATH = os.path.join(_RA_DIR, "review_log.csv")
CORRECTIONS_PATH = os.path.join(_RA_DIR, "human_corrections.csv")


# ============================================================
# VALID DECISIONS
# ============================================================

VALID_DECISIONS = {
    "Accept",
    "Correct",
    "Reject",
    "Needs More Evidence",
}


# ============================================================
# INTERNAL HELPERS
# ============================================================

def _ensure_review_log():
    """Create review_log.csv with headers if it does not exist."""
    if not os.path.isfile(REVIEW_LOG_PATH):
        with open(REVIEW_LOG_PATH, "w", newline="", encoding="utf-8") as fh:
            writer = csv.writer(fh)
            writer.writerow([
                "case_id",
                "timestamp",
                "ai_category",
                "rule_status",
                "comparison_agreement",
                "decision",
                "correction",
                "comment"
            ])


def _ensure_corrections_log():
    """Create human_corrections.csv with headers if it does not exist."""
    if not os.path.isfile(CORRECTIONS_PATH):
        with open(CORRECTIONS_PATH, "w", newline="", encoding="utf-8") as fh:
            writer = csv.writer(fh)
            writer.writerow([
                "case_id",
                "timestamp",
                "ai_output",
                "human_correction",
                "reason"
            ])


# ============================================================
# PUBLIC API
# ============================================================

def record_review(
    case_id,
    ai_result,
    rule_result,
    comparison,
    decision,
    correction="",
    comment=""
):
    """
    Record a human review decision to review_log.csv.

    Parameters
    ----------
    case_id : str
    ai_result : dict   — parsed Gemini response
    rule_result : dict — deterministic checker result
    comparison : dict  — comparison output
    decision : str     — one of VALID_DECISIONS
    correction : str   — optional human-corrected diagnosis text
    comment : str      — optional reviewer comment

    Returns
    -------
    dict with keys: success, error (on failure)
    """

    if decision not in VALID_DECISIONS:
        return {
            "success": False,
            "error": (
                f"Invalid decision '{decision}'. "
                f"Must be one of: {sorted(VALID_DECISIONS)}"
            )
        }

    _ensure_review_log()

    ai_category = str(ai_result.get("category", "UNKNOWN")) if ai_result else "UNKNOWN"
    rule_status = str(rule_result.get("status", "UNKNOWN")) if rule_result else "UNKNOWN"
    agreement = str(comparison.get("agreement", "UNKNOWN")) if comparison else "UNKNOWN"

    row = [
        str(case_id),
        datetime.now(timezone.utc).isoformat(),
        ai_category,
        rule_status,
        agreement,
        decision,
        str(correction).strip(),
        str(comment).strip()
    ]

    try:
        with open(REVIEW_LOG_PATH, "a", newline="", encoding="utf-8") as fh:
            csv.writer(fh).writerow(row)
    except OSError as exc:
        return {
            "success": False,
            "error": f"Failed to write review log: {exc}"
        }

    # If the reviewer provided a correction, also record it separately
    if correction and correction.strip():
        record_correction(
            case_id=case_id,
            ai_output=str(ai_result.get("root_cause", "")) if ai_result else "",
            correction=correction,
            reason=comment
        )

    return {"success": True}


def record_correction(case_id, ai_output, correction, reason=""):
    """
    Record a human correction to human_corrections.csv.

    The original AI output is preserved alongside the correction.
    This function does NOT overwrite any existing AI output.
    """

    _ensure_corrections_log()

    row = [
        str(case_id),
        datetime.now(timezone.utc).isoformat(),
        str(ai_output).strip(),
        str(correction).strip(),
        str(reason).strip()
    ]

    try:
        with open(CORRECTIONS_PATH, "a", newline="", encoding="utf-8") as fh:
            csv.writer(fh).writerow(row)
        return {"success": True}
    except OSError as exc:
        return {
            "success": False,
            "error": f"Failed to write corrections log: {exc}"
        }


def get_review_for_case(case_id):
    """
    Load the most recent human review for a case.

    Returns
    -------
    dict or None
        Most recent review row as a dict, or None if no review exists.
    """

    if not os.path.isfile(REVIEW_LOG_PATH):
        return None

    case_id_str = str(case_id)
    last_review = None

    try:
        with open(REVIEW_LOG_PATH, "r", newline="", encoding="utf-8") as fh:
            reader = csv.DictReader(fh)
            for row in reader:
                if row.get("case_id") == case_id_str:
                    last_review = dict(row)
    except OSError:
        return None

    return last_review


def load_all_reviews():
    """
    Load the complete review log.

    Returns
    -------
    list of dict
    """

    if not os.path.isfile(REVIEW_LOG_PATH):
        return []

    try:
        with open(REVIEW_LOG_PATH, "r", newline="", encoding="utf-8") as fh:
            reader = csv.DictReader(fh)
            return [dict(row) for row in reader]
    except OSError:
        return []
