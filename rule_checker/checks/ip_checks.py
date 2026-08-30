# IP, subnet-mask and gateway checks.
import ipaddress


def check_ip_address(actual_ip, expected_ip):
    """
    Check whether the actual IP address matches
    the expected IP address.
    """

    actual = str(actual_ip).strip()
    expected = str(expected_ip).strip()

    if actual == expected:
        return {
            "check": "IP Address",
            "passed": True,
            "status": "PASS",
            "message": (
                f"Correct IP address: {actual}."
            ),
            "expected": expected,
            "actual": actual,
            "severity": "INFO"
        }

    return {
        "check": "IP Address",
        "passed": False,
        "status": "FAIL",
        "message": (
            f"Incorrect IP address. "
            f"Expected {expected}, but found {actual}."
        ),
        "expected": expected,
        "actual": actual,
        "severity": "ERROR"
    }


def check_subnet_membership(ip_address, subnet):
    """
    Check whether an IP address belongs to
    the specified subnet.
    """

    try:
        ip = ipaddress.ip_address(
            str(ip_address).strip()
        )

        network = ipaddress.ip_network(
            str(subnet).strip(),
            strict=False
        )

    except ValueError as error:

        return {
            "check": "Subnet Membership",
            "passed": False,
            "status": "ERROR",
            "message": f"Invalid IP or subnet: {error}",
            "expected": subnet,
            "actual": ip_address,
            "severity": "ERROR"
        }

    if ip in network:

        return {
            "check": "Subnet Membership",
            "passed": True,
            "status": "PASS",
            "message": (
                f"{ip} belongs to subnet {network}."
            ),
            "expected": str(network),
            "actual": str(ip),
            "severity": "INFO"
        }

    return {
        "check": "Subnet Membership",
        "passed": False,
        "status": "FAIL",
        "message": (
            f"{ip} does not belong to subnet {network}."
        ),
        "expected": str(network),
        "actual": str(ip),
        "severity": "ERROR"
    }


def check_default_gateway(
    actual_gateway,
    expected_gateway
):
    """
    Check whether the configured default gateway
    matches the expected gateway.
    """

    actual = str(actual_gateway).strip()
    expected = str(expected_gateway).strip()

    if actual == expected:

        return {
            "check": "Default Gateway",
            "passed": True,
            "status": "PASS",
            "message": (
                f"Correct default gateway: {actual}."
            ),
            "expected": expected,
            "actual": actual,
            "severity": "INFO"
        }

    return {
        "check": "Default Gateway",
        "passed": False,
        "status": "FAIL",
        "message": (
            f"Incorrect default gateway. "
            f"Expected {expected}, "
            f"but found {actual}."
        ),
        "expected": expected,
        "actual": actual,
        "severity": "ERROR"
    }