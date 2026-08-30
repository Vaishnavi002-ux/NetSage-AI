from rule_checker.checker import check_case


print("\n======================================")
print("NETSAGE CENTRAL RULE CHECKER TEST")
print("======================================")


# ============================================================
# VLAN
# ============================================================

vlan_case = {
    "case_id": "C001",
    "concept": "VLAN",
    "expected_vlan": 20
}

vlan_evidence = {
    "interfaces": [
        {
            "interface": "Fa0/1",
            "name": "PC1",
            "status": "connected",
            "vlan": "10"
        },
        {
            "interface": "Fa0/2",
            "name": "PC2",
            "status": "connected",
            "vlan": "20"
        }
    ]
}

vlan_result = check_case(
    vlan_case,
    vlan_evidence
)

print("\n[VLAN]")
print(vlan_result)


# ============================================================
# IP / GATEWAY
# ============================================================

ip_case = {
    "case_id": "C002",
    "concept": "Gateway",
    "expected_gateway": "192.168.1.1"
}

ip_evidence = {
    "actual_gateway": "192.168.1.254"
}

ip_result = check_case(
    ip_case,
    ip_evidence
)

print("\n[IP / GATEWAY]")
print(ip_result)


# ============================================================
# INTERFACE
# ============================================================

interface_case = {
    "case_id": "C003",
    "concept": "Interface"
}

interface_evidence = {
    "status": "up",
    "protocol": "up"
}

interface_result = check_case(
    interface_case,
    interface_evidence
)

print("\n[INTERFACE]")
print(interface_result)


# ============================================================
# ROUTING
# ============================================================

routing_case = {
    "case_id": "C004",
    "concept": "Routing",
    "expected_network": "192.168.20.0/24"
}

routing_evidence = {
    "routing_table": [
        "192.168.10.0/24",
        "192.168.20.0/24",
        "0.0.0.0/0"
    ]
}

routing_result = check_case(
    routing_case,
    routing_evidence
)

print("\n[ROUTING]")
print(routing_result)


# ============================================================
# DHCP
# ============================================================

dhcp_case = {
    "case_id": "C005",
    "concept": "DHCP",
    "expected_network": "192.168.10.0/24"
}

dhcp_evidence = {
    "actual_ip": "192.168.10.25"
}

dhcp_result = check_case(
    dhcp_case,
    dhcp_evidence
)

print("\n[DHCP]")
print(dhcp_result)


# ============================================================
# DNS
# ============================================================

dns_case = {
    "case_id": "C006",
    "concept": "DNS",
    "expected_ip": "8.8.8.8"
}

dns_evidence = {
    "resolved_ip": "8.8.8.8"
}

dns_result = check_case(
    dns_case,
    dns_evidence
)

print("\n[DNS]")
print(dns_result)


# ============================================================
# ACL
# ============================================================

acl_case = {
    "case_id": "C007",
    "concept": "ACL",
    "expected_action": "deny"
}

acl_evidence = {
    "actual_action": "deny"
}

acl_result = check_case(
    acl_case,
    acl_evidence
)

print("\n[ACL]")
print(acl_result)


# ============================================================
# NAT
# ============================================================

nat_case = {
    "case_id": "C008",
    "concept": "NAT",
    "expected_translation": "203.0.113.10"
}

nat_evidence = {
    "inside_local": "192.168.1.10",
    "translated_address": "203.0.113.10"
}

nat_result = check_case(
    nat_case,
    nat_evidence
)

print("\n[NAT]")
print(nat_result)


# ============================================================
# WIRELESS
# ============================================================

wireless_case = {
    "case_id": "C009",
    "concept": "Wireless"
}

wireless_evidence = {
    "connected": True,
    "expected_connected": True
}

wireless_result = check_case(
    wireless_case,
    wireless_evidence
)

print("\n[WIRELESS]")
print(wireless_result)