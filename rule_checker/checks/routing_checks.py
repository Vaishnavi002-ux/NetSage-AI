# Routing-table and default-route checks.
def check_route_exists(
    routing_table,
    expected_network
):
    """
    Check whether a required network exists
    in the routing table.

    routing_table:
        Iterable/list of network entries.

    expected_network:
        Network that should be present.
    """

    expected = str(expected_network).strip()

    routes = [
        str(route).strip()
        for route in routing_table
    ]

    if expected in routes:
        return {
            "check": "Route Existence",
            "passed": True,
            "status": "PASS",
            "message": (
                f"Route to {expected} exists "
                f"in the routing table."
            ),
            "expected": expected,
            "actual": expected,
            "severity": "INFO"
        }

    return {
        "check": "Route Existence",
        "passed": False,
        "status": "FAIL",
        "message": (
            f"Required route to {expected} "
            f"was not found."
        ),
        "expected": expected,
        "actual": routes,
        "severity": "ERROR"
    }


def check_default_route(
    routing_table,
    default_route="0.0.0.0/0"
):
    """
    Check whether a default route exists.
    """

    expected = str(default_route).strip()

    routes = [
        str(route).strip()
        for route in routing_table
    ]

    if expected in routes:
        return {
            "check": "Default Route",
            "passed": True,
            "status": "PASS",
            "message": (
                "Default route exists in the "
                "routing table."
            ),
            "expected": expected,
            "actual": expected,
            "severity": "INFO"
        }

    return {
        "check": "Default Route",
        "passed": False,
        "status": "FAIL",
        "message": (
            "Default route is missing from "
            "the routing table."
        ),
        "expected": expected,
        "actual": routes,
        "severity": "ERROR"
    }


def check_route_next_hop(
    route,
    expected_next_hop
):
    """
    Check whether a route uses the expected
    next-hop address.

    route should be a dictionary such as:

    {
        "network": "192.168.20.0/24",
        "next_hop": "192.168.1.2"
    }
    """

    actual_next_hop = str(
        route.get("next_hop", "")
    ).strip()

    expected = str(
        expected_next_hop
    ).strip()

    if actual_next_hop == expected:
        return {
            "check": "Route Next Hop",
            "passed": True,
            "status": "PASS",
            "message": (
                f"Route uses the correct "
                f"next-hop {expected}."
            ),
            "expected": expected,
            "actual": actual_next_hop,
            "severity": "INFO"
        }

    return {
        "check": "Route Next Hop",
        "passed": False,
        "status": "FAIL",
        "message": (
            f"Incorrect next-hop. "
            f"Expected {expected}, "
            f"but found {actual_next_hop}."
        ),
        "expected": expected,
        "actual": actual_next_hop,
        "severity": "ERROR"
    }