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


print("\n================================")
print("INTERFACE RULE CHECKS")
print("================================")


print("\n1. Interface Status")

print(
    check_interface_status(
        "up",
        "up"
    )
)

print(
    check_interface_status(
        "down",
        "up"
    )
)


print("\n2. Interface Protocol")

print(
    check_interface_protocol(
        "up",
        "up"
    )
)

print(
    check_interface_protocol(
        "down",
        "up"
    )
)


print("\n3. Interface Up/Up")

print(
    check_interface_up_up(
        "up",
        "up"
    )
)

print(
    check_interface_up_up(
        "down",
        "up"
    )
)


print("\n================================")
print("ROUTING RULE CHECKS")
print("================================")


routing_table = [
    "192.168.10.0/24",
    "192.168.20.0/24",
    "0.0.0.0/0"
]


print("\n4. Route Existence")

print(
    check_route_exists(
        routing_table,
        "192.168.20.0/24"
    )
)

print(
    check_route_exists(
        routing_table,
        "192.168.30.0/24"
    )
)


print("\n5. Default Route")

print(
    check_default_route(
        routing_table
    )
)

print(
    check_default_route(
        [
            "192.168.10.0/24"
        ]
    )
)


print("\n6. Route Next Hop")

route = {
    "network": "192.168.20.0/24",
    "next_hop": "192.168.1.2"
}

print(
    check_route_next_hop(
        route,
        "192.168.1.2"
    )
)

print(
    check_route_next_hop(
        route,
        "192.168.1.3"
    )
)