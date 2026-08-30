from rule_checker.evidence_parser import (
    parse_evidence
)


# ============================================================
# SIMULATED CISCO OUTPUT
# ============================================================

raw_evidence = {

    "show interfaces status": """
Switch#show interfaces status

Port      Name       Status       Vlan
Fa0/1     PC1        connected    10
Fa0/2     PC2        connected    20
Fa0/3     PC3        notconnect   1
""",

    "show vlan brief": """
Switch#show vlan brief

VLAN Name                             Status    Ports
1    default                          active    Fa0/3
10   STUDENTS                         active    Fa0/1
20   STAFF                            active    Fa0/2
""",

    "show ip interface brief": """
Router#show ip interface brief

Interface              IP-Address      OK? Method Status                Protocol
GigabitEthernet0/0     192.168.1.1     YES manual up                    up
GigabitEthernet0/1     192.168.2.1     YES manual down                  down
""",

    "show ip route": """
Router#show ip route

C    192.168.1.0/24 is directly connected
S    192.168.20.0/24 [1/0] via 192.168.1.2
S*   0.0.0.0/0 [1/0] via 192.168.1.1
"""
}


# ============================================================
# PARSE
# ============================================================

evidence = parse_evidence(
    raw_evidence
)


# ============================================================
# DISPLAY
# ============================================================

print("\n================================")
print("NETSAGE EVIDENCE PARSER")
print("================================")


print("\nINTERFACES:")
print(
    evidence.get(
        "interfaces",
        []
    )
)


print("\nVLANS:")
print(
    evidence.get(
        "vlans",
        []
    )
)


print("\nIP INTERFACES:")
print(
    evidence.get(
        "ip_interfaces",
        []
    )
)


print("\nROUTES:")
print(
    evidence.get(
        "routes",
        []
    )
)