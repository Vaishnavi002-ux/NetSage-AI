def check_vlan_assignment(actual_vlan, expected_vlan):
    """
    Check whether the actual VLAN matches the expected VLAN.
    """

    actual = int(str(actual_vlan).strip())
    expected = int(str(expected_vlan).strip())

    if actual == expected:
        return {
            "check": "VLAN Assignment",
            "passed": True,
            "status": "PASS",
            "message": (
                f"Correct VLAN assignment. "
                f"Device is assigned to VLAN {actual}."
            ),
            "expected": expected,
            "actual": actual,
            "severity": "INFO"
        }

    return {
        "check": "VLAN Assignment",
        "passed": False,
        "status": "FAIL",
        "message": (
            f"Incorrect VLAN assignment. "
            f"Expected VLAN {expected}, "
            f"but device is assigned to VLAN {actual}."
        ),
        "expected": expected,
        "actual": actual,
        "severity": "ERROR"
    }


def check_case_vlan(case, evidence):
    """
    Run VLAN validation for one complete network case.

    This function connects the case information and
    parsed/collected evidence to the VLAN checker.
    """

    results = []

    expected_vlan = case.get("expected_vlan")

    if expected_vlan is None:
        return {
            "status": "INSUFFICIENT_EVIDENCE",
            "message": "Expected VLAN is not available.",
            "checks": []
        }

    interfaces = evidence.get("interfaces", [])

    if not interfaces:
        return {
            "status": "INSUFFICIENT_EVIDENCE",
            "message": "No interface VLAN evidence was provided.",
            "checks": []
        }

    for interface in interfaces:

        actual_vlan = interface.get("vlan")

        if actual_vlan is None:
            continue

        result = check_vlan_assignment(
            actual_vlan,
            expected_vlan
        )

        result["interface"] = interface.get(
            "interface",
            "Unknown"
        )

        results.append(result)

    if not results:
        return {
            "status": "INSUFFICIENT_EVIDENCE",
            "message": "No usable VLAN information was found.",
            "checks": []
        }

    failed = any(
        result["status"] == "FAIL"
        for result in results
    )

    return {
        "status": "FAIL" if failed else "PASS",
        "message": (
            f"{len(results)} VLAN check(s) performed."
        ),
        "checks": results
    }