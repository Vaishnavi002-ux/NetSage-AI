from rule_checker.checks.ip_checks import (
    check_ip_address,
    check_subnet_membership,
    check_default_gateway
)


print("\n===== IP RULE CHECKER =====")


print("\n1. IP Address")

print(
    check_ip_address(
        "192.168.1.10",
        "192.168.1.10"
    )
)

print(
    check_ip_address(
        "192.168.1.20",
        "192.168.1.10"
    )
)


print("\n2. Subnet Membership")

print(
    check_subnet_membership(
        "192.168.1.20",
        "192.168.1.0/24"
    )
)

print(
    check_subnet_membership(
        "192.168.2.20",
        "192.168.1.0/24"
    )
)


print("\n3. Default Gateway")

print(
    check_default_gateway(
        "192.168.1.1",
        "192.168.1.1"
    )
)

print(
    check_default_gateway(
        "192.168.1.254",
        "192.168.1.1"
    )
)