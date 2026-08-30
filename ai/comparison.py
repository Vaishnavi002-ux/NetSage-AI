def normalize_text(value):
    """
    Convert a value into normalized text
    for comparison.
    """

    if value is None:
        return ""

    return str(value).strip().lower()


def extract_ai_status(ai_result):
    """
    Extract the useful status from the parsed
    AI diagnosis.

    AI may not explicitly return PASS/FAIL,
    so we primarily use the diagnosis text.
    """

    if not ai_result:
        return "UNKNOWN"

    status = ai_result.get("status")

    if status:
        normalized = normalize_text(status)

        if normalized in {
            "pass",
            "fail",
            "error"
        }:
            return normalized.upper()

    return "UNKNOWN"


def extract_ai_root_cause(ai_result):
    """
    Extract the AI root-cause statement.
    """

    if not ai_result:
        return ""

    return normalize_text(
        ai_result.get(
            "root_cause",
            ""
        )
    )


def extract_rule_status(rule_result):
    """
    Extract the deterministic rule result.
    """

    if not rule_result:
        return "UNKNOWN"

    status = rule_result.get(
        "status",
        "UNKNOWN"
    )

    return str(status).strip().upper()


def compare_ai_and_rules(
    ai_result,
    rule_result
):
    """
    Compare AI diagnosis with deterministic
    rule-checking results.

    This function does NOT decide which system
    is correct.

    It only determines whether the two systems
    agree.
    """

    ai_status = extract_ai_status(
        ai_result
    )

    rule_status = extract_rule_status(
        rule_result
    )

    # --------------------------------------------------------
    # Rule result unavailable
    # --------------------------------------------------------

    if rule_status in {
        "UNKNOWN",
        "INSUFFICIENT_EVIDENCE",
        "UNSUPPORTED"
    }:

        return {
            "agreement": "UNKNOWN",
            "ai_status": ai_status,
            "rule_status": rule_status,
            "message": (
                "Rule checker did not produce "
                "a usable result."
            )
        }

    # --------------------------------------------------------
    # AI result unavailable
    # --------------------------------------------------------

    if ai_status == "UNKNOWN":

        return {
            "agreement": "UNKNOWN",
            "ai_status": ai_status,
            "rule_status": rule_status,
            "message": (
                "AI diagnosis did not provide "
                "a usable status."
            )
        }

    # --------------------------------------------------------
    # Agreement
    # --------------------------------------------------------

    if ai_status == rule_status:

        return {
            "agreement": "YES",
            "ai_status": ai_status,
            "rule_status": rule_status,
            "message": (
                "AI diagnosis and deterministic "
                "rule checker agree."
            )
        }

    # --------------------------------------------------------
    # Disagreement
    # --------------------------------------------------------

    return {
        "agreement": "NO",
        "ai_status": ai_status,
        "rule_status": rule_status,
        "message": (
            "AI diagnosis and deterministic "
            "rule checker disagree. "
            "Human review is recommended."
        )
        }


def build_combined_result(
    case,
    ai_result,
    rule_result
):
    """
    Create the final combined NetSage result.
    """

    comparison = compare_ai_and_rules(
        ai_result,
        rule_result
    )

    return {
        "case_id": case.get(
            "case_id",
            "UNKNOWN"
        ),

        "concept": case.get(
            "concept",
            "UNKNOWN"
        ),

        "ai": ai_result,

        "rules": rule_result,

        "comparison": comparison
    }