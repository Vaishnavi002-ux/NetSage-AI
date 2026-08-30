"""
dashboard/charts.py

Chart helper functions for the NetSage-AI Streamlit dashboard.

All functions return plain Python dicts or Streamlit-compatible
data structures. Rendering is handled by app.py using
st.bar_chart / st.plotly_chart / st.altair_chart.
"""

import pandas as pd


def category_bar_data(by_category):
    """
    Convert the by_category dict into a DataFrame for st.bar_chart.

    Parameters
    ----------
    by_category : dict  {concept: count}

    Returns
    -------
    pandas.DataFrame  with columns ['Category', 'Cases']
    """

    if not by_category:
        return pd.DataFrame(columns=["Category", "Cases"])

    return pd.DataFrame(
        list(by_category.items()),
        columns=["Category", "Cases"]
    ).sort_values("Cases", ascending=False)


def severity_bar_data(by_severity):
    """
    Convert the by_severity dict into a DataFrame for st.bar_chart.

    Parameters
    ----------
    by_severity : dict  {severity: count}

    Returns
    -------
    pandas.DataFrame  with columns ['Severity', 'Cases']
    """

    if not by_severity:
        return pd.DataFrame(columns=["Severity", "Cases"])

    # Order High → Medium → Low
    order = ["High", "Medium", "Low"]
    rows = [
        (sev, by_severity.get(sev, 0))
        for sev in order
        if sev in by_severity
    ]
    # Append any unexpected values
    for sev, count in by_severity.items():
        if sev not in order:
            rows.append((sev, count))

    return pd.DataFrame(rows, columns=["Severity", "Cases"])


def agreement_bar_data(agreement_count, disagreement_count, unknown_count):
    """
    Build a bar chart DataFrame for AI/Rule agreement distribution.

    Returns
    -------
    pandas.DataFrame  with columns ['Result', 'Count']
    """

    data = {
        "Agree": agreement_count,
        "Disagree": disagreement_count,
        "Unknown": unknown_count
    }

    return pd.DataFrame(
        list(data.items()),
        columns=["Result", "Count"]
    )


def decision_bar_data(metrics):
    """
    Build a bar chart DataFrame for human review decision distribution.

    Parameters
    ----------
    metrics : dict  (output of compute_metrics)

    Returns
    -------
    pandas.DataFrame  with columns ['Decision', 'Count']
    """

    data = [
        ("Accept", metrics.get("accepted_count", 0)),
        ("Correct", metrics.get("corrected_count", 0)),
        ("Reject", metrics.get("rejected_count", 0)),
        ("Needs More Evidence", metrics.get("needs_evidence_count", 0)),
    ]

    return pd.DataFrame(data, columns=["Decision", "Count"])


def checks_table_data(rule_result):
    """
    Convert rule checker 'checks' list into a display DataFrame.

    Parameters
    ----------
    rule_result : dict  (checker output)

    Returns
    -------
    pandas.DataFrame
    """

    checks = rule_result.get("checks", []) if rule_result else []

    if not checks:
        return pd.DataFrame()

    rows = []
    for check in checks:
        rows.append({
            "Check": check.get("check", ""),
            "Status": check.get("status", ""),
            "Expected": check.get("expected", ""),
            "Actual": check.get("actual", ""),
            "Severity": check.get("severity", ""),
            "Message": check.get("message", ""),
        })

    return pd.DataFrame(rows)
