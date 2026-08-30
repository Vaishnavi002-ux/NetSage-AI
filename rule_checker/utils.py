def make_result(
    check_name,
    passed,
    message,
    expected=None,
    actual=None,
    severity="ERROR"
):
    return {
        "check": check_name,
        "passed": bool(passed),
        "status": "PASS" if passed else "FAIL",
        "message": message,
        "expected": expected,
        "actual": actual,
        "severity": "INFO" if passed else severity,
    }


def get_case_text(case):
    if case is None:
        return ""

    if isinstance(case, str):
        return case

    if not isinstance(case, dict):
        return str(case)

    for key in (
        "case_text",
        "description",
        "problem",
        "issue",
        "text",
        "input",
        "prompt",
    ):
        value = case.get(key)

        if value is not None:
            return str(value)

    return ""


def normalize_vlan(vlan):
    if vlan is None:
        return None

    if isinstance(vlan, int):
        return vlan

    value = str(vlan).strip()

    if value.lower().startswith("vlan"):
        value = value[4:].strip()

    try:
        return int(value)
    except ValueError:
        return None