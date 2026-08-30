def check_dhcp_address(
    actual_ip,
    expected_network
):
    """
    Check whether a DHCP-assigned IP belongs
    to the expected network.
    """

    import ipaddress

    try:
        ip = ipaddress.ip_address(
            str(actual_ip).strip()
        )

        network = ipaddress.ip_network(
            str(expected_network).strip(),
            strict=False
        )

    except ValueError as error:

        return {
            "check": "DHCP Address",
            "passed": False,
            "status": "ERROR",
            "message": str(error),
            "severity": "ERROR"
        }

    if ip in network:
        return {
            "check": "DHCP Address",
            "passed": True,
            "status": "PASS",
            "message": (
                f"DHCP address {ip} belongs "
                f"to {network}."
            ),
            "severity": "INFO"
        }

    return {
        "check": "DHCP Address",
        "passed": False,
        "status": "FAIL",
        "message": (
            f"DHCP address {ip} does not belong "
            f"to {network}."
        ),
        "severity": "ERROR"
    }


def check_dns_resolution(
    resolved_ip,
    expected_ip
):
    """
    Validate a DNS resolution result.
    """

    actual = str(resolved_ip).strip()
    expected = str(expected_ip).strip()

    if actual == expected:
        return {
            "check": "DNS Resolution",
            "passed": True,
            "status": "PASS",
            "message": (
                f"DNS correctly resolved to {actual}."
            ),
            "expected": expected,
            "actual": actual,
            "severity": "INFO"
        }

    return {
        "check": "DNS Resolution",
        "passed": False,
        "status": "FAIL",
        "message": (
            f"DNS resolution mismatch. "
            f"Expected {expected}, found {actual}."
        ),
        "expected": expected,
        "actual": actual,
        "severity": "ERROR"
    }


def check_acl_action(
    expected_action,
    actual_action
):
    """
    Validate whether ACL behavior matches
    the expected permit/deny action.
    """

    expected = str(
        expected_action
    ).strip().lower()

    actual = str(
        actual_action
    ).strip().lower()

    if expected == actual:
        return {
            "check": "ACL Action",
            "passed": True,
            "status": "PASS",
            "message": (
                f"ACL behavior correctly results "
                f"in '{actual}'."
            ),
            "expected": expected,
            "actual": actual,
            "severity": "INFO"
        }

    return {
        "check": "ACL Action",
        "passed": False,
        "status": "FAIL",
        "message": (
            f"ACL behavior mismatch. "
            f"Expected '{expected}', "
            f"but observed '{actual}'."
        ),
        "expected": expected,
        "actual": actual,
        "severity": "ERROR"
    }


def check_nat_translation(
    inside_local,
    translated_address,
    expected_translation
):
    """
    Validate a NAT translation.
    """

    actual = str(
        translated_address
    ).strip()

    expected = str(
        expected_translation
    ).strip()

    if actual == expected:
        return {
            "check": "NAT Translation",
            "passed": True,
            "status": "PASS",
            "message": (
                f"NAT translation for {inside_local} "
                f"is correct."
            ),
            "expected": expected,
            "actual": actual,
            "severity": "INFO"
        }

    return {
        "check": "NAT Translation",
        "passed": False,
        "status": "FAIL",
        "message": (
            f"Incorrect NAT translation for "
            f"{inside_local}. Expected {expected}, "
            f"found {actual}."
        ),
        "expected": expected,
        "actual": actual,
        "severity": "ERROR"
    }


def check_wireless_association(
    connected,
    expected=True
):
    """
    Check whether a wireless client is associated
    with the expected access point/network.
    """

    actual = bool(connected)

    if actual == expected:
        return {
            "check": "Wireless Association",
            "passed": True,
            "status": "PASS",
            "message": (
                "Wireless client association "
                "is correct."
            ),
            "expected": expected,
            "actual": actual,
            "severity": "INFO"
        }

    return {
        "check": "Wireless Association",
        "passed": False,
        "status": "FAIL",
        "message": (
            "Wireless client association does "
            "not match the expected state."
        ),
        "expected": expected,
        "actual": actual,
        "severity": "ERROR"
    }