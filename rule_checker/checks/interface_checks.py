# Interface status checks.
def check_interface_status(
    actual_status,
    expected_status="up"
):
    """
    Check whether a network interface has the
    expected operational status.
    """

    actual = str(actual_status).strip().lower()
    expected = str(expected_status).strip().lower()

    if actual == expected:
        return {
            "check": "Interface Status",
            "passed": True,
            "status": "PASS",
            "message": (
                f"Interface status is correctly "
                f"'{actual}'."
            ),
            "expected": expected,
            "actual": actual,
            "severity": "INFO"
        }

    return {
        "check": "Interface Status",
        "passed": False,
        "status": "FAIL",
        "message": (
            f"Incorrect interface status. "
            f"Expected '{expected}', "
            f"but found '{actual}'."
        ),
        "expected": expected,
        "actual": actual,
        "severity": "ERROR"
    }


def check_interface_protocol(
    actual_protocol,
    expected_protocol="up"
):
    """
    Check whether the interface line protocol
    has the expected state.
    """

    actual = str(actual_protocol).strip().lower()
    expected = str(expected_protocol).strip().lower()

    if actual == expected:
        return {
            "check": "Interface Protocol",
            "passed": True,
            "status": "PASS",
            "message": (
                f"Interface protocol is correctly "
                f"'{actual}'."
            ),
            "expected": expected,
            "actual": actual,
            "severity": "INFO"
        }

    return {
        "check": "Interface Protocol",
        "passed": False,
        "status": "FAIL",
        "message": (
            f"Incorrect interface protocol. "
            f"Expected '{expected}', "
            f"but found '{actual}'."
        ),
        "expected": expected,
        "actual": actual,
        "severity": "ERROR"
    }


def check_interface_up_up(
    status,
    protocol
):
    """
    Check whether an interface is operationally
    up/up.
    """

    actual_status = str(status).strip().lower()
    actual_protocol = str(protocol).strip().lower()

    passed = (
        actual_status == "up"
        and actual_protocol == "up"
    )

    if passed:
        return {
            "check": "Interface Up/Up",
            "passed": True,
            "status": "PASS",
            "message": (
                "Interface is operationally up/up."
            ),
            "expected": "up/up",
            "actual": "up/up",
            "severity": "INFO"
        }

    return {
        "check": "Interface Up/Up",
        "passed": False,
        "status": "FAIL",
        "message": (
            "Interface is not operationally up/up. "
            f"Current state is "
            f"{actual_status}/{actual_protocol}."
        ),
        "expected": "up/up",
        "actual": (
            f"{actual_status}/{actual_protocol}"
        ),
        "severity": "ERROR"
    }