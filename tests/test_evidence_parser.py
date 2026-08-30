from rule_checker.evidence_parser import (
    parse_vlan_brief,
    parse_interface_status,
    parse_ip_interface_brief
)


# ============================================================
# TEST 1 — VLAN
# ============================================================

vlan_output = """
Switch#show vlan brief

VLAN Name                             Status    Ports
---- -------------------------------- --------- -------------------------------
1    default                          active    Fa0/5, Fa0/6
10   Faculty                          active    Fa0/1, Fa0/2
20   Students                         active    Fa0/3, Fa0/4
"""

vlans = parse_vlan_brief(vlan_output)

print("\n===== VLAN EVIDENCE =====")

for vlan in vlans:

    print(
        vlan.get("vlan"),
        vlan
    )


# ============================================================
# TEST 2 — INTERFACE STATUS
# ============================================================

interface_output = """
Switch#show interfaces status

Port      Name       Status       Vlan
Fa0/1     PC1        connected    10
Fa0/2     PC2        connected    20
Fa0/3     Server     notconnect   20
"""

interfaces = parse_interface_status(interface_output)

print("\n===== INTERFACE EVIDENCE =====")

for interface in interfaces:

    print(interface)


# ============================================================
# TEST 3 — IP INTERFACE BRIEF
# ============================================================

ip_output = """
Router#show ip interface brief

Interface              IP-Address      OK? Method Status                Protocol
GigabitEthernet0/0      192.168.1.1    YES manual up                    up
GigabitEthernet0/1      192.168.20.1   YES manual up                    up
"""

ip_interfaces = parse_ip_interface_brief(ip_output)

print("\n===== IP INTERFACE EVIDENCE =====")

for interface in ip_interfaces:

    print(interface)