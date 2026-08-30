import ipaddress
import re

from rule_checker.utils import make_result


def check_ip_address(expected_ip, actual_ip):

    if not expected_ip or not actual_ip:
        return make_result(
            "IP Address",
            False,
            "Expected or actual IP address is missing.",
            expected_ip,
            actual_ip,
        )

    try:
        expected = ipaddress.ip_address(str(expected_ip))
        actual = ipaddress.ip_address(str(actual_ip))
    except ValueError:
        return make_result(
            "IP Address",
            False,
            "Invalid IP address format.",
            expected_ip,
            actual_ip,
        )

    if expected == actual:
        return make_result(
            "IP Address",
            True,
            f"IP address is correctly configured as {actual}.",
            str(expected),
            str(actual),
        )

    return make_result(
        "IP Address",
        False,
        f"Incorrect IP address. Expected {expected}, got {actual}.",
        str(expected),
        str(actual),
    )


def check_interface_status(status):

    if status is None:
        return make_result(
            "Interface Status",
            False,
            "Interface status is missing.",
            "up",
            None,
        )

    normalized = str(status).strip().lower()

    if normalized in {"up", "up/up", "connected", "active"}:
        return make_result(
            "Interface Status",
            True,
            "Interface is operational.",
            "up",
            normalized,
        )

    return make_result(
        "Interface Status",
        False,
        f"Interface is not operational: {status}.",
        "up",
        status,
    )


def check_ospf_neighbor(expected_state, actual_state):

    if not expected_state or not actual_state:
        return make_result(
            "OSPF Neighbor",
            False,
            "OSPF neighbor state information is missing.",
            expected_state,
            actual_state,
        )

    expected = str(expected_state).strip().lower()
    actual = str(actual_state).strip().lower()

    if expected == actual:
        return make_result(
            "OSPF Neighbor",
            True,
            f"OSPF neighbor is in the expected state: {actual_state}.",
            expected_state,
            actual_state,
        )

    return make_result(
        "OSPF Neighbor",
        False,
        (
            f"Incorrect OSPF neighbor state. "
            f"Expected {expected_state}, got {actual_state}."
        ),
        expected_state,
        actual_state,
    )


def check_acl(expected_action, actual_action):

    if not expected_action or not actual_action:
        return make_result(
            "ACL Rule",
            False,
            "ACL expected or actual action is missing.",
            expected_action,
            actual_action,
        )

    expected = str(expected_action).strip().lower()
    actual = str(actual_action).strip().lower()

    if expected == actual:
        return make_result(
            "ACL Rule",
            True,
            f"ACL action is correctly configured as {actual}.",
            expected,
            actual,
        )

    return make_result(
        "ACL Rule",
        False,
        f"ACL action mismatch. Expected {expected}, got {actual}.",
        expected,
        actual,
    )


def check_dhcp(expected_status, actual_status):

    expected = str(expected_status).strip().lower()
    actual = str(actual_status).strip().lower()

    if expected == actual:
        return make_result(
            "DHCP",
            True,
            f"DHCP status is correct: {actual_status}.",
            expected,
            actual,
        )

    return make_result(
        "DHCP",
        False,
        f"DHCP status mismatch. Expected {expected_status}, got {actual_status}.",
        expected,
        actual,
    )


def check_nat(expected_status, actual_status):

    expected = str(expected_status).strip().lower()
    actual = str(actual_status).strip().lower()

    if expected == actual:
        return make_result(
            "NAT",
            True,
            f"NAT configuration is correct: {actual_status}.",
            expected,
            actual,
        )

    return make_result(
        "NAT",
        False,
        f"NAT configuration mismatch. Expected {expected_status}, got {actual_status}.",
        expected,
        actual,
    )


def check_routing(expected_route, actual_route):

    if not expected_route or not actual_route:
        return make_result(
            "Routing",
            False,
            "Expected or actual route is missing.",
            expected_route,
            actual_route,
        )

    if str(expected_route).strip() == str(actual_route).strip():
        return make_result(
            "Routing",
            True,
            "Routing configuration is correct.",
            expected_route,
            actual_route,
        )

    return make_result(
        "Routing",
        False,
        "Routing configuration does not match.",
        expected_route,
        actual_route,
    )