"""
Scaffold script — creates data/evidence/C001/ through C030/
with realistic simulated Cisco CLI evidence files.

Each file is clearly marked SIMULATED at the top.
Replace contents with real Packet Tracer output when available.

Run from project root:
    .venv\Scripts\python.exe scripts\create_evidence_files.py
"""

import os


EVIDENCE_ROOT = os.path.join(
    os.path.dirname(os.path.dirname(__file__)),
    "data", "evidence"
)


def write_file(path, content):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(content)
    print(f"  created: {os.path.relpath(path)}")


# ============================================================
# Evidence definitions per case
# ============================================================

CASES = {

    # ----------------------------------------------------------
    # C001 — VLAN: Wrong VLAN assignment (port in VLAN 10, should be 20)
    # ----------------------------------------------------------
    "C001": {
        "show_vlan_brief.txt": """\
# EVIDENCE STATUS: SIMULATED
# Case: C001 — Wrong VLAN assignment
# Replace with real Packet Tracer output when available.
Switch#show vlan brief

VLAN Name                             Status    Ports
---- -------------------------------- --------- -------------------------------
1    default                          active    Fa0/5, Fa0/6
10   HR                               active    Fa0/1
20   SALES                            active    Fa0/2
""",
        "show_interfaces_status.txt": """\
# EVIDENCE STATUS: SIMULATED
# Case: C001 — Wrong VLAN assignment
Switch#show interfaces status

Port      Name       Status       Vlan       Duplex  Speed Type
Fa0/1     PC-A       connected    10         a-full  100   10/100BaseTX
Fa0/2     PC-B       connected    20         a-full  100   10/100BaseTX
""",
    },

    # ----------------------------------------------------------
    # C002 — VLAN: Missing VLAN (VLAN 20 not created on switch)
    # ----------------------------------------------------------
    "C002": {
        "show_vlan_brief.txt": """\
# EVIDENCE STATUS: SIMULATED
# Case: C002 — Missing VLAN 20
Switch#show vlan brief

VLAN Name                             Status    Ports
---- -------------------------------- --------- -------------------------------
1    default                          active    Fa0/1, Fa0/2, Fa0/3
10   STUDENTS                         active
""",
    },

    # ----------------------------------------------------------
    # C003 — VLAN: VLAN 20 not allowed on trunk
    # ----------------------------------------------------------
    "C003": {
        "show_vlan_brief.txt": """\
# EVIDENCE STATUS: SIMULATED
# Case: C003 — VLAN 20 not allowed on trunk
Switch#show vlan brief

VLAN Name                             Status    Ports
---- -------------------------------- --------- -------------------------------
1    default                          active
10   USERS                            active    Fa0/1
20   SERVERS                          active    Fa0/2
""",
        "show_interfaces_status.txt": """\
# EVIDENCE STATUS: SIMULATED
# Case: C003 — VLAN 20 not allowed on trunk
Switch#show interfaces status

Port      Name       Status       Vlan
Fa0/1     PC1        connected    10
Fa0/2     Server1    connected    20
Gi0/1     Uplink     connected    trunk
""",
    },

    # ----------------------------------------------------------
    # C004 — VLAN: Inter-VLAN routing — subinterface mismatch
    # ----------------------------------------------------------
    "C004": {
        "show_ip_interface_brief.txt": """\
# EVIDENCE STATUS: SIMULATED
# Case: C004 — Inter-VLAN routing subinterface mismatch
Router#show ip interface brief

Interface              IP-Address      OK? Method Status                Protocol
GigabitEthernet0/0     unassigned      YES unset  up                    up
GigabitEthernet0/0.10  192.168.10.1    YES manual up                    up
GigabitEthernet0/0.30  192.168.20.1    YES manual up                    up
""",
        "show_vlan_brief.txt": """\
# EVIDENCE STATUS: SIMULATED
# Case: C004 — Inter-VLAN routing subinterface mismatch
Switch#show vlan brief

VLAN Name                             Status    Ports
---- -------------------------------- --------- -------------------------------
1    default                          active
10   VLAN10                           active    Fa0/1
20   VLAN20                           active    Fa0/2
""",
    },

    # ----------------------------------------------------------
    # C005 — VLAN: Port moved to wrong VLAN
    # ----------------------------------------------------------
    "C005": {
        "show_interfaces_status.txt": """\
# EVIDENCE STATUS: SIMULATED
# Case: C005 — Port moved to wrong VLAN
Switch#show interfaces status

Port      Name       Status       Vlan
Fa0/1     UserPC     connected    1
Fa0/2     Other      connected    20
""",
        "show_vlan_brief.txt": """\
# EVIDENCE STATUS: SIMULATED
# Case: C005 — Port moved to wrong VLAN
Switch#show vlan brief

VLAN Name                             Status    Ports
---- -------------------------------- --------- -------------------------------
1    default                          active    Fa0/1
20   STAFF                            active    Fa0/2
""",
    },

    # ----------------------------------------------------------
    # C006 — Gateway: Default gateway outside subnet
    # ----------------------------------------------------------
    "C006": {
        "show_ip_interface_brief.txt": """\
# EVIDENCE STATUS: SIMULATED
# Case: C006 — Default gateway mismatch
Router#show ip interface brief

Interface              IP-Address      OK? Method Status                Protocol
GigabitEthernet0/0     192.168.1.1     YES manual up                    up
GigabitEthernet0/1     10.0.0.1        YES manual up                    up
""",
        "ping.txt": """\
# EVIDENCE STATUS: SIMULATED
# Case: C006 — Default gateway mismatch
C:\\> ping 192.168.1.1

Pinging 192.168.1.1 with 32 bytes of data:
Request timed out.
Request timed out.
Request timed out.
Request timed out.

Ping statistics for 192.168.1.1:
    Packets: Sent = 4, Received = 0, Lost = 4 (100% loss)
""",
    },

    # ----------------------------------------------------------
    # C007 — Gateway: Server has wrong default gateway
    # ----------------------------------------------------------
    "C007": {
        "show_ip_interface_brief.txt": """\
# EVIDENCE STATUS: SIMULATED
# Case: C007 — Server has incorrect default gateway
Router#show ip interface brief

Interface              IP-Address      OK? Method Status                Protocol
GigabitEthernet0/0     192.168.1.1     YES manual up                    up
""",
        "ping.txt": """\
# EVIDENCE STATUS: SIMULATED
# Case: C007 — Server has incorrect default gateway
Server> ping 192.168.2.10

Pinging 192.168.2.10 with 32 bytes of data:
Request timed out.
Request timed out.

Ping statistics:
    Packets: Sent = 2, Received = 0, Lost = 2 (100% loss)
""",
    },

    # ----------------------------------------------------------
    # C008 — Gateway: Host has wrong IP configuration
    # ----------------------------------------------------------
    "C008": {
        "show_ip_interface_brief.txt": """\
# EVIDENCE STATUS: SIMULATED
# Case: C008 — Host IP misconfiguration
Router#show ip interface brief

Interface              IP-Address      OK? Method Status                Protocol
GigabitEthernet0/0     192.168.1.1     YES manual up                    up
""",
        "ping.txt": """\
# EVIDENCE STATUS: SIMULATED
# Case: C008 — Host IP misconfiguration
PC> ping 192.168.1.1

Pinging 192.168.1.1:
Request timed out.
Request timed out.

Ping statistics:
    Packets: Sent = 2, Received = 0, Lost = 2 (100% loss)
""",
    },

    # ----------------------------------------------------------
    # C009 — DHCP: Client gets APIPA address
    # ----------------------------------------------------------
    "C009": {
        "show_ip_interface_brief.txt": """\
# EVIDENCE STATUS: SIMULATED
# Case: C009 — DHCP failure (client APIPA)
Router#show ip interface brief

Interface              IP-Address      OK? Method Status                Protocol
GigabitEthernet0/0     192.168.1.1     YES manual up                    up
GigabitEthernet0/1     unassigned      YES unset  up                    down
""",
        "ping.txt": """\
# EVIDENCE STATUS: SIMULATED
# Case: C009 — DHCP failure (APIPA)
Client> ping 192.168.1.1

Pinging 192.168.1.1:
Request timed out.
Request timed out.

Ping statistics:
    Packets: Sent = 2, Received = 0, Lost = 2 (100% loss)
""",
    },

    # ----------------------------------------------------------
    # C010 — DHCP: Clients get addresses from wrong subnet
    # ----------------------------------------------------------
    "C010": {
        "show_ip_interface_brief.txt": """\
# EVIDENCE STATUS: SIMULATED
# Case: C010 — DHCP wrong pool (clients get 10.0.0.x, should be 192.168.10.x)
Router#show ip interface brief

Interface              IP-Address      OK? Method Status                Protocol
GigabitEthernet0/0     192.168.10.1    YES manual up                    up
""",
        "show_ip_route.txt": """\
# EVIDENCE STATUS: SIMULATED
# Case: C010 — DHCP wrong pool
Router#show ip route

C    192.168.10.0/24 is directly connected, GigabitEthernet0/0
C    10.0.0.0/24 is directly connected, GigabitEthernet0/1
S*   0.0.0.0/0 [1/0] via 10.0.0.254
""",
    },

    # ----------------------------------------------------------
    # C011 — DHCP: Client gets IP but incorrect gateway from DHCP
    # ----------------------------------------------------------
    "C011": {
        "show_ip_interface_brief.txt": """\
# EVIDENCE STATUS: SIMULATED
# Case: C011 — DHCP provides wrong default gateway
Router#show ip interface brief

Interface              IP-Address      OK? Method Status                Protocol
GigabitEthernet0/0     192.168.1.1     YES manual up                    up
""",
        "ping.txt": """\
# EVIDENCE STATUS: SIMULATED
# Case: C011 — DHCP wrong gateway
Client> ping 8.8.8.8

Pinging 8.8.8.8:
Request timed out.
Request timed out.

Ping statistics:
    Packets: Sent = 2, Received = 0, Lost = 2 (100% loss)
""",
    },

    # ----------------------------------------------------------
    # C012 — DHCP: Clients get wrong DNS server from DHCP
    # ----------------------------------------------------------
    "C012": {
        "show_ip_interface_brief.txt": """\
# EVIDENCE STATUS: SIMULATED
# Case: C012 — DHCP provides wrong DNS server
Router#show ip interface brief

Interface              IP-Address      OK? Method Status                Protocol
GigabitEthernet0/0     192.168.1.1     YES manual up                    up
""",
    },

    # ----------------------------------------------------------
    # C013 — DNS: Can ping by IP but not hostname
    # ----------------------------------------------------------
    "C013": {
        "ping.txt": """\
# EVIDENCE STATUS: SIMULATED
# Case: C013 — DNS resolution failure
Client> ping 192.168.1.100

Pinging 192.168.1.100:
Reply from 192.168.1.100: bytes=32 time<1ms
Reply from 192.168.1.100: bytes=32 time<1ms

Ping statistics:
    Packets: Sent = 2, Received = 2, Lost = 0 (0% loss)

Client> ping www.server.local
Ping request could not find host www.server.local.
""",
        "show_ip_route.txt": """\
# EVIDENCE STATUS: SIMULATED
# Case: C013 — DNS resolution failure
Router#show ip route

C    192.168.1.0/24 is directly connected, GigabitEthernet0/0
S*   0.0.0.0/0 [1/0] via 10.0.0.254
""",
    },

    # ----------------------------------------------------------
    # C014 — DNS: DNS server unreachable from one subnet
    # ----------------------------------------------------------
    "C014": {
        "show_ip_route.txt": """\
# EVIDENCE STATUS: SIMULATED
# Case: C014 — DNS server unreachable from VLAN
Router#show ip route

C    192.168.10.0/24 is directly connected, GigabitEthernet0/0
C    192.168.20.0/24 is directly connected, GigabitEthernet0/1
""",
        "ping.txt": """\
# EVIDENCE STATUS: SIMULATED
# Case: C014 — DNS unreachable
Client> ping 8.8.8.8

Pinging 8.8.8.8:
Request timed out.
Request timed out.

Ping statistics:
    Packets: Sent = 2, Received = 0, Lost = 2 (100% loss)
""",
    },

    # ----------------------------------------------------------
    # C015 — DNS: A record points to wrong IP
    # ----------------------------------------------------------
    "C015": {
        "ping.txt": """\
# EVIDENCE STATUS: SIMULATED
# Case: C015 — Incorrect DNS A record
Client> ping server.local

Pinging 192.168.1.200 with 32 bytes of data:
Request timed out.
Request timed out.

Ping statistics:
    Packets: Sent = 2, Received = 0, Lost = 2 (100% loss)
""",
    },

    # ----------------------------------------------------------
    # C016 — Routing: Missing route to remote subnet
    # ----------------------------------------------------------
    "C016": {
        "show_ip_route.txt": """\
# EVIDENCE STATUS: SIMULATED
# Case: C016 — Missing route to 192.168.20.0/24
Router#show ip route

C    192.168.1.0/24 is directly connected, GigabitEthernet0/0
C    10.0.0.0/30 is directly connected, Serial0/0/0
""",
        "ping.txt": """\
# EVIDENCE STATUS: SIMULATED
# Case: C016 — Missing route
PC> ping 192.168.20.10

Pinging 192.168.20.10:
Request timed out.
Request timed out.

Ping statistics:
    Packets: Sent = 2, Received = 0, Lost = 2 (100% loss)
""",
    },

    # ----------------------------------------------------------
    # C017 — Routing: Static route with wrong next hop
    # ----------------------------------------------------------
    "C017": {
        "show_ip_route.txt": """\
# EVIDENCE STATUS: SIMULATED
# Case: C017 — Static route wrong next hop
Router#show ip route

C    192.168.1.0/24 is directly connected, GigabitEthernet0/0
S    192.168.20.0/24 [1/0] via 10.0.0.3
C    10.0.0.0/30 is directly connected, Serial0/0/0
""",
    },

    # ----------------------------------------------------------
    # C018 — Routing: Missing default route
    # ----------------------------------------------------------
    "C018": {
        "show_ip_route.txt": """\
# EVIDENCE STATUS: SIMULATED
# Case: C018 — Missing default route
Router#show ip route

C    192.168.1.0/24 is directly connected, GigabitEthernet0/0
C    10.0.0.0/30 is directly connected, Serial0/0/0
""",
        "ping.txt": """\
# EVIDENCE STATUS: SIMULATED
# Case: C018 — Missing default route
PC> ping 8.8.8.8

Pinging 8.8.8.8:
Request timed out.
Request timed out.

Ping statistics:
    Packets: Sent = 2, Received = 0, Lost = 2 (100% loss)
""",
    },

    # ----------------------------------------------------------
    # C019 — Routing: Route not saved to startup config
    # ----------------------------------------------------------
    "C019": {
        "show_ip_route.txt": """\
# EVIDENCE STATUS: SIMULATED
# Case: C019 — Route not in startup config (after reload, route missing)
Router#show ip route

C    192.168.1.0/24 is directly connected, GigabitEthernet0/0
""",
    },

    # ----------------------------------------------------------
    # C020 — Routing: OSPF neighbor not forming
    # ----------------------------------------------------------
    "C020": {
        "show_ip_route.txt": """\
# EVIDENCE STATUS: SIMULATED
# Case: C020 — OSPF neighbor not forming
Router#show ip route

C    192.168.1.0/24 is directly connected, GigabitEthernet0/0
C    10.0.0.0/30 is directly connected, Serial0/0/0
""",
        "show_ip_interface_brief.txt": """\
# EVIDENCE STATUS: SIMULATED
# Case: C020 — OSPF neighbor not forming
Router#show ip interface brief

Interface              IP-Address      OK? Method Status                Protocol
GigabitEthernet0/0     192.168.1.1     YES manual up                    up
Serial0/0/0            10.0.0.1        YES manual up                    up
""",
    },

    # ----------------------------------------------------------
    # C021 — ACL: ACL blocks ICMP (ping fails, app works)
    # ----------------------------------------------------------
    "C021": {
        "show_access_lists.txt": """\
# EVIDENCE STATUS: SIMULATED
# Case: C021 — ACL blocks ICMP
Router#show access-lists

Extended IP access list 100
    10 deny icmp any any (25 matches)
    20 permit ip any any
""",
        "ping.txt": """\
# EVIDENCE STATUS: SIMULATED
# Case: C021 — ICMP blocked by ACL
Client> ping 192.168.2.1

Pinging 192.168.2.1:
Request timed out.
Request timed out.

Ping statistics:
    Packets: Sent = 2, Received = 0, Lost = 2 (100% loss)
""",
    },

    # ----------------------------------------------------------
    # C022 — ACL: ACL blocks HTTPS (TCP/443)
    # ----------------------------------------------------------
    "C022": {
        "show_access_lists.txt": """\
# EVIDENCE STATUS: SIMULATED
# Case: C022 — ACL blocks HTTPS
Router#show access-lists

Extended IP access list 101
    10 deny tcp any any eq 443 (12 matches)
    20 permit ip any any
""",
    },

    # ----------------------------------------------------------
    # C023 — ACL: Guest VLAN can access internal server (missing deny)
    # ----------------------------------------------------------
    "C023": {
        "show_access_lists.txt": """\
# EVIDENCE STATUS: SIMULATED
# Case: C023 — Missing guest isolation ACL rule
Router#show access-lists

Extended IP access list GUEST_IN
    10 permit ip 192.168.30.0 0.0.0.255 any
""",
        "show_ip_route.txt": """\
# EVIDENCE STATUS: SIMULATED
# Case: C023 — Guest isolation missing
Router#show ip route

C    192.168.10.0/24 is directly connected, GigabitEthernet0/0
C    192.168.30.0/24 is directly connected, GigabitEthernet0/1
S*   0.0.0.0/0 [1/0] via 10.0.0.1
""",
    },

    # ----------------------------------------------------------
    # C024 — ACL: ACL order/direction issue
    # ----------------------------------------------------------
    "C024": {
        "show_access_lists.txt": """\
# EVIDENCE STATUS: SIMULATED
# Case: C024 — ACL order/direction issue
Router#show access-lists

Extended IP access list 102
    10 deny ip 192.168.1.0 0.0.0.255 any
    20 permit ip host 192.168.1.50 any
""",
    },

    # ----------------------------------------------------------
    # C025 — NAT: NAT inside/outside not fully configured
    # ----------------------------------------------------------
    "C025": {
        "show_ip_nat_translations.txt": """\
# EVIDENCE STATUS: SIMULATED
# Case: C025 — NAT inside/outside incomplete
Router#show ip nat translations

Pro  Inside global      Inside local       Outside local      Outside global
--- No translations ---
""",
        "show_ip_route.txt": """\
# EVIDENCE STATUS: SIMULATED
# Case: C025 — NAT not working
Router#show ip route

C    192.168.1.0/24 is directly connected, GigabitEthernet0/0
C    203.0.113.0/30 is directly connected, GigabitEthernet0/1
S*   0.0.0.0/0 [1/0] via 203.0.113.1
""",
    },

    # ----------------------------------------------------------
    # C026 — NAT: NAT ACL doesn't match inside subnet
    # ----------------------------------------------------------
    "C026": {
        "show_ip_nat_translations.txt": """\
# EVIDENCE STATUS: SIMULATED
# Case: C026 — NAT ACL mismatch
Router#show ip nat translations

Pro  Inside global      Inside local       Outside local      Outside global
--- No translations ---
""",
        "show_access_lists.txt": """\
# EVIDENCE STATUS: SIMULATED
# Case: C026 — NAT ACL mismatch
Router#show access-lists

Standard IP access list NAT_ACL
    10 permit 192.168.2.0 0.0.0.255
""",
    },

    # ----------------------------------------------------------
    # C027 — NAT: One subnet excluded from NAT rule
    # ----------------------------------------------------------
    "C027": {
        "show_ip_nat_translations.txt": """\
# EVIDENCE STATUS: SIMULATED
# Case: C027 — NAT partial coverage (192.168.2.x not translated)
Router#show ip nat translations

Pro  Inside global      Inside local       Outside local      Outside global
tcp  203.0.113.10:1025  192.168.1.10:1025  8.8.8.8:53        8.8.8.8:53
""",
    },

    # ----------------------------------------------------------
    # C028 — Wireless: Wireless client gets no IP (DHCP path broken)
    # ----------------------------------------------------------
    "C028": {
        "show_ip_interface_brief.txt": """\
# EVIDENCE STATUS: SIMULATED
# Case: C028 — Wireless DHCP path broken
Router#show ip interface brief

Interface              IP-Address      OK? Method Status                Protocol
GigabitEthernet0/0     192.168.1.1     YES manual up                    up
GigabitEthernet0/1     192.168.30.1    YES manual up                    up
""",
        "ping.txt": """\
# EVIDENCE STATUS: SIMULATED
# Case: C028 — Wireless DHCP failure
Wireless-Client> ping 192.168.30.1

Pinging 192.168.30.1:
Request timed out.
Request timed out.

Ping statistics:
    Packets: Sent = 2, Received = 0, Lost = 2 (100% loss)
""",
    },

    # ----------------------------------------------------------
    # C029 — Wireless: Wireless client can't reach internal services (ACL)
    # ----------------------------------------------------------
    "C029": {
        "show_access_lists.txt": """\
# EVIDENCE STATUS: SIMULATED
# Case: C029 — Wireless ACL blocks internal services
Router#show access-lists

Extended IP access list WIRELESS_IN
    10 deny ip 192.168.30.0 0.0.0.255 192.168.10.0 0.0.0.255
    20 permit ip any any
""",
        "show_ip_route.txt": """\
# EVIDENCE STATUS: SIMULATED
# Case: C029 — Wireless ACL
Router#show ip route

C    192.168.10.0/24 is directly connected, GigabitEthernet0/0
C    192.168.30.0/24 is directly connected, GigabitEthernet0/1
""",
    },

    # ----------------------------------------------------------
    # C030 — Wireless: SSID/security mismatch
    # ----------------------------------------------------------
    "C030": {
        "show_ip_interface_brief.txt": """\
# EVIDENCE STATUS: SIMULATED
# Case: C030 — SSID/security mismatch
Router#show ip interface brief

Interface              IP-Address      OK? Method Status                Protocol
GigabitEthernet0/0     192.168.1.1     YES manual up                    up
""",
    },
}


# ============================================================
# Write all evidence files
# ============================================================

def main():
    print(f"Evidence root: {EVIDENCE_ROOT}")
    print()

    for case_id, files in CASES.items():
        case_dir = os.path.join(EVIDENCE_ROOT, case_id)
        os.makedirs(case_dir, exist_ok=True)
        print(f"[{case_id}]")

        for filename, content in files.items():
            path = os.path.join(case_dir, filename)
            write_file(path, content)

    print()
    print(f"Done. Created evidence for {len(CASES)} cases.")


if __name__ == "__main__":
    main()
