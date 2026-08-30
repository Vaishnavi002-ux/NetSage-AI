from rule_checker.checks.vlan_checks import check_case_vlan

from rule_checker.checks.ip_checks import (
    check_ip_address,
    check_subnet_membership,
    check_default_gateway
)

from rule_checker.checks.interface_checks import (
    check_interface_status,
    check_interface_protocol,
    check_interface_up_up
)

from rule_checker.checks.routing_checks import (
    check_route_exists,
    check_default_route,
    check_route_next_hop
)

from rule_checker.checks.service_checks import (
    check_dhcp_address,
    check_dns_resolution,
    check_acl_action,
    check_nat_translation,
    check_wireless_association
)


def check_case(case, evidence):
    """
    Central deterministic rule-checking controller.

    The function receives one network case and its
    available evidence, then sends the case to the
    appropriate deterministic checks.

    Returns a structured result containing:

        status
        concept
        checks
        message
    """

    concept = str(
        case.get("concept", "")
    ).strip().lower()

    # ---------------------------------------------------------
    # VLAN
    # ---------------------------------------------------------

    if concept == "vlan":

        return check_vlan_case(
            case,
            evidence
        )

    # ---------------------------------------------------------
    # IP / ADDRESSING / GATEWAY
    # ---------------------------------------------------------

    if concept in {
        "ip",
        "ip addressing",
        "ip address",
        "gateway",
        "ip/gateway",
        "ip / gateway"
    }:

        return check_ip_case(
            case,
            evidence
        )

    # ---------------------------------------------------------
    # INTERFACE
    # ---------------------------------------------------------

    if concept in {
        "interface",
        "interfaces",
        "interface status"
    }:

        return check_interface_case(
            case,
            evidence
        )

    # ---------------------------------------------------------
    # ROUTING
    # ---------------------------------------------------------

    if concept in {
        "routing",
        "static routing",
        "routing protocol"
    }:

        return check_routing_case(
            case,
            evidence
        )

    # ---------------------------------------------------------
    # DHCP
    # ---------------------------------------------------------

    if concept == "dhcp":

        return check_dhcp_case(
            case,
            evidence
        )

    # ---------------------------------------------------------
    # DNS
    # ---------------------------------------------------------

    if concept == "dns":

        return check_dns_case(
            case,
            evidence
        )

    # ---------------------------------------------------------
    # ACL
    # ---------------------------------------------------------

    if concept in {
        "acl",
        "access control list"
    }:

        return check_acl_case(
            case,
            evidence
        )

    # ---------------------------------------------------------
    # NAT
    # ---------------------------------------------------------

    if concept == "nat":

        return check_nat_case(
            case,
            evidence
        )

    # ---------------------------------------------------------
    # WIRELESS
    # ---------------------------------------------------------

    if concept in {
        "wireless",
        "wifi",
        "wi-fi"
    }:

        return check_wireless_case(
            case,
            evidence
        )

    # ---------------------------------------------------------
    # Unsupported concept
    # ---------------------------------------------------------

    return {
        "status": "UNSUPPORTED",
        "concept": concept,
        "message": (
            f"No deterministic rule handler "
            f"exists for concept '{concept}'."
        ),
        "checks": []
    }


# =============================================================
# VLAN
# =============================================================

def check_vlan_case(case, evidence):
    """
    Run VLAN validation.
    """

    return check_case_vlan(
        case,
        evidence
    )


# =============================================================
# IP / GATEWAY
# =============================================================

def check_ip_case(case, evidence):
    """
    Run IP, subnet and gateway checks.

    Expected evidence keys:

        actual_ip
        expected_ip
        ip_address
        subnet
        actual_gateway
        expected_gateway
    """

    results = []

    # ---------------------------------------------------------
    # IP address
    # ---------------------------------------------------------

    actual_ip = evidence.get("actual_ip")
    expected_ip = evidence.get(
        "expected_ip",
        case.get("expected_ip")
    )

    if actual_ip is not None and expected_ip is not None:

        results.append(
            check_ip_address(
                actual_ip,
                expected_ip
            )
        )

    # ---------------------------------------------------------
    # Subnet
    # ---------------------------------------------------------

    ip_address = evidence.get(
        "ip_address",
        actual_ip
    )

    subnet = evidence.get(
        "subnet",
        case.get("expected_subnet")
    )

    if ip_address is not None and subnet is not None:

        results.append(
            check_subnet_membership(
                ip_address,
                subnet
            )
        )

    # ---------------------------------------------------------
    # Gateway
    # ---------------------------------------------------------

    actual_gateway = evidence.get(
        "actual_gateway"
    )

    expected_gateway = evidence.get(
        "expected_gateway",
        case.get("expected_gateway")
    )

    if (
        actual_gateway is not None
        and expected_gateway is not None
    ):

        results.append(
            check_default_gateway(
                actual_gateway,
                expected_gateway
            )
        )

    return build_result(
        "IP / Gateway",
        results
    )


# =============================================================
# INTERFACE
# =============================================================

def check_interface_case(case, evidence):
    """
    Run interface status and protocol checks.

    Expected evidence keys:

        status
        protocol
    """

    results = []

    status = evidence.get("status")
    protocol = evidence.get("protocol")

    expected_status = evidence.get(
        "expected_status",
        "up"
    )

    expected_protocol = evidence.get(
        "expected_protocol",
        "up"
    )

    if status is not None:

        results.append(
            check_interface_status(
                status,
                expected_status
            )
        )

    if protocol is not None:

        results.append(
            check_interface_protocol(
                protocol,
                expected_protocol
            )
        )

    if (
        status is not None
        and protocol is not None
    ):

        results.append(
            check_interface_up_up(
                status,
                protocol
            )
        )

    return build_result(
        "Interface",
        results
    )


# =============================================================
# ROUTING
# =============================================================

def check_routing_case(case, evidence):
    """
    Run routing validation.

    Expected evidence keys:

        routing_table
        expected_network
        expected_next_hop
        route
    """

    results = []

    routing_table = evidence.get(
        "routing_table",
        []
    )

    expected_network = evidence.get(
        "expected_network",
        case.get("expected_network")
    )

    # ---------------------------------------------------------
    # Required route
    # ---------------------------------------------------------

    if expected_network is not None:

        results.append(
            check_route_exists(
                routing_table,
                expected_network
            )
        )

    # ---------------------------------------------------------
    # Default route
    # ---------------------------------------------------------

    check_default = evidence.get(
        "check_default_route",
        False
    )

    if check_default:

        results.append(
            check_default_route(
                routing_table
            )
        )

    # ---------------------------------------------------------
    # Next hop
    # ---------------------------------------------------------

    route = evidence.get("route")

    expected_next_hop = evidence.get(
        "expected_next_hop",
        case.get("expected_next_hop")
    )

    if (
        route is not None
        and expected_next_hop is not None
    ):

        results.append(
            check_route_next_hop(
                route,
                expected_next_hop
            )
        )

    return build_result(
        "Routing",
        results
    )


# =============================================================
# DHCP
# =============================================================

def check_dhcp_case(case, evidence):
    """
    Validate DHCP-assigned address.
    """

    actual_ip = evidence.get(
        "actual_ip"
    )

    expected_network = evidence.get(
        "expected_network",
        case.get("expected_network")
    )

    results = []

    if (
        actual_ip is not None
        and expected_network is not None
    ):

        results.append(
            check_dhcp_address(
                actual_ip,
                expected_network
            )
        )

    return build_result(
        "DHCP",
        results
    )


# =============================================================
# DNS
# =============================================================

def check_dns_case(case, evidence):
    """
    Validate DNS resolution.
    """

    resolved_ip = evidence.get(
        "resolved_ip"
    )

    expected_ip = evidence.get(
        "expected_ip",
        case.get("expected_ip")
    )

    results = []

    if (
        resolved_ip is not None
        and expected_ip is not None
    ):

        results.append(
            check_dns_resolution(
                resolved_ip,
                expected_ip
            )
        )

    return build_result(
        "DNS",
        results
    )


# =============================================================
# ACL
# =============================================================

def check_acl_case(case, evidence):
    """
    Validate ACL behavior.
    """

    actual_action = evidence.get(
        "actual_action"
    )

    expected_action = evidence.get(
        "expected_action",
        case.get("expected_action")
    )

    results = []

    if (
        actual_action is not None
        and expected_action is not None
    ):

        results.append(
            check_acl_action(
                expected_action,
                actual_action
            )
        )

    return build_result(
        "ACL",
        results
    )


# =============================================================
# NAT
# =============================================================

def check_nat_case(case, evidence):
    """
    Validate NAT translation.
    """

    inside_local = evidence.get(
        "inside_local"
    )

    translated_address = evidence.get(
        "translated_address"
    )

    expected_translation = evidence.get(
        "expected_translation",
        case.get("expected_translation")
    )

    results = []

    if (
        inside_local is not None
        and translated_address is not None
        and expected_translation is not None
    ):

        results.append(
            check_nat_translation(
                inside_local,
                translated_address,
                expected_translation
            )
        )

    return build_result(
        "NAT",
        results
    )


# =============================================================
# WIRELESS
# =============================================================

def check_wireless_case(case, evidence):
    """
    Validate wireless client association.
    """

    connected = evidence.get(
        "connected"
    )

    expected = evidence.get(
        "expected_connected",
        True
    )

    results = []

    if connected is not None:

        results.append(
            check_wireless_association(
                connected,
                expected
            )
        )

    return build_result(
        "Wireless",
        results
    )


# =============================================================
# RESULT BUILDER
# =============================================================

def build_result(concept, results):
    """
    Create a consistent result structure for every
    rule-checking category.
    """

    if not results:

        return {
            "status": "INSUFFICIENT_EVIDENCE",
            "concept": concept,
            "message": (
                f"No usable evidence was provided "
                f"for {concept} validation."
            ),
            "checks": []
        }

    failed = [
        result
        for result in results
        if result.get("status") == "FAIL"
    ]

    errors = [
        result
        for result in results
        if result.get("status") == "ERROR"
    ]

    if errors:

        status = "ERROR"

    elif failed:

        status = "FAIL"

    else:

        status = "PASS"

    return {
        "status": status,
        "concept": concept,
        "message": (
            f"{len(results)} deterministic "
            f"check(s) performed."
        ),
        "checks": results
    }