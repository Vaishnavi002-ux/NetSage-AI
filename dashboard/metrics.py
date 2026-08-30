"""
dashboard/metrics.py

Computes NetSage-AI evaluation metrics from actual review data.

Metrics are NEVER fabricated.
They are computed only from cases that have been evaluated
(i.e., have a human review entry in review_log.csv).
"""


def compute_metrics(cases_df, reviews):
    """
    Compute dashboard metrics.

    Parameters
    ----------
    cases_df : pandas.DataFrame
        The full cases.csv dataset.
    reviews : list of dict
        All rows from review_log.csv (may be empty).

    Returns
    -------
    dict
        All computed metrics. Accuracy metrics are None when
        no reviewed cases exist (to avoid fabricating numbers).
    """

    total_cases = len(cases_df)

    # --------------------------------------------------------
    # Cases by category
    # --------------------------------------------------------

    by_category = (
        cases_df["concept"]
        .value_counts()
        .to_dict()
    )

    # --------------------------------------------------------
    # Cases by severity
    # --------------------------------------------------------

    by_severity = (
        cases_df["severity"]
        .value_counts()
        .to_dict()
    )

    # --------------------------------------------------------
    # Review-based metrics
    # --------------------------------------------------------

    reviewed_count = len(reviews)

    if reviewed_count == 0:
        return {
            "total_cases": total_cases,
            "by_category": by_category,
            "by_severity": by_severity,
            "reviewed_count": 0,
            "accepted_count": 0,
            "corrected_count": 0,
            "rejected_count": 0,
            "needs_evidence_count": 0,
            "ai_accuracy": None,
            "agreement_count": 0,
            "disagreement_count": 0,
            "unknown_count": 0,
            "agreement_rate": None,
            "insufficient_evidence_count": 0,
            "note": (
                "No cases have been reviewed yet. "
                "Accuracy metrics will appear once human reviews are submitted."
            )
        }

    # Decision counts
    accepted = sum(
        1 for r in reviews if r.get("decision") == "Accept"
    )
    corrected = sum(
        1 for r in reviews if r.get("decision") == "Correct"
    )
    rejected = sum(
        1 for r in reviews if r.get("decision") == "Reject"
    )
    needs_evidence = sum(
        1 for r in reviews if r.get("decision") == "Needs More Evidence"
    )

    # AI accuracy = accepted / reviewed (only count definitive decisions)
    definitive = accepted + corrected + rejected
    ai_accuracy = (
        round(accepted / definitive * 100, 1)
        if definitive > 0
        else None
    )

    # Agreement counts
    agreement_count = sum(
        1 for r in reviews
        if r.get("comparison_agreement") == "YES"
    )
    disagreement_count = sum(
        1 for r in reviews
        if r.get("comparison_agreement") == "NO"
    )
    unknown_count = sum(
        1 for r in reviews
        if r.get("comparison_agreement") == "UNKNOWN"
    )

    agreement_rate = (
        round(agreement_count / reviewed_count * 100, 1)
        if reviewed_count > 0
        else None
    )

    # Insufficient evidence
    insufficient_evidence_count = sum(
        1 for r in reviews
        if r.get("rule_status") == "INSUFFICIENT_EVIDENCE"
    )

    return {
        "total_cases": total_cases,
        "by_category": by_category,
        "by_severity": by_severity,
        "reviewed_count": reviewed_count,
        "accepted_count": accepted,
        "corrected_count": corrected,
        "rejected_count": rejected,
        "needs_evidence_count": needs_evidence,
        "ai_accuracy": ai_accuracy,
        "agreement_count": agreement_count,
        "disagreement_count": disagreement_count,
        "unknown_count": unknown_count,
        "agreement_rate": agreement_rate,
        "insufficient_evidence_count": insufficient_evidence_count,
        "note": None
    }
