import re


# ============================================================
# SHOW INTERFACES STATUS
# ============================================================

def parse_interface_status(output):
    """
    Parse Cisco:

        show interfaces status

    Example:

        Port      Name       Status       Vlan
        Fa0/1     PC1        connected    10
        Fa0/2     PC2        connected    20
    """

    interfaces = []

    if not output:
        return interfaces

    for line in output.splitlines():

        line = line.strip()

        if not line:
            continue

        # Skip headings
        if line.lower().startswith("port"):
            continue

        if line.lower().startswith("switch#"):
            continue

        # Cisco interface status format
        match = re.match(
            r"^(\S+)\s+"
            r"(\S+)\s+"
            r"(connected|notconnect|disabled|err-disabled)\s+"
            r"(\S+)",
            line,
            re.IGNORECASE
        )

        if match:

            interfaces.append({
                "interface": match.group(1),
                "name": match.group(2),
                "status": match.group(3),
                "vlan": match.group(4)
            })

    return interfaces


# ============================================================
# SHOW VLAN BRIEF
# ============================================================

def parse_vlan_brief(output):
    """
    Parse Cisco:

        show vlan brief

    Example:

        VLAN Name                             Status    Ports
        1    default                          active    Fa0/3
        10   STUDENTS                         active    Fa0/1
        20   STAFF                            active    Fa0/2
    """

    vlans = []

    if not output:
        return vlans

    for line in output.splitlines():

        line = line.strip()

        match = re.match(
            r"^(\d+)\s+"
            r"(.+?)\s+"
            r"(active|act/unsup|suspended|"
            r"act/lshut|shutdown)\s*"
            r"(.*)$",
            line,
            re.IGNORECASE
        )

        if match:

            vlan_id = match.group(1)
            name = match.group(2).strip()
            status = match.group(3).strip()
            ports = match.group(4).strip()

            vlans.append({
                "vlan": vlan_id,
                "name": name,
                "status": status,
                "ports": ports
            })

    return vlans


# ============================================================
# SHOW IP INTERFACE BRIEF
# ============================================================

def parse_ip_interface_brief(output):
    """
    Parse Cisco:

        show ip interface brief

    Example:

        Interface              IP-Address      OK? Method Status
        GigabitEthernet0/0     192.168.1.1     YES manual up
        GigabitEthernet0/1     192.168.2.1     YES manual down
    """

    interfaces = []

    if not output:
        return interfaces

    for line in output.splitlines():

        line = line.strip()

        if not line:
            continue

        if line.lower().startswith("interface"):
            continue

        if line.lower().startswith("router#"):
            continue

        match = re.match(
            r"^(\S+)\s+"
            r"(\S+)\s+"
            r"(YES|NO)\s+"
            r"(\S+)\s+"
            r"(\S+)\s+"
            r"(\S+)",
            line,
            re.IGNORECASE
        )

        if match:

            interfaces.append({
                "interface": match.group(1),
                "ip_address": match.group(2),
                "ok": match.group(3),
                "method": match.group(4),
                "status": match.group(5),
                "protocol": match.group(6)
            })

    return interfaces


# ============================================================
# SHOW IP ROUTE
# ============================================================

def parse_ip_route(output):
    """
    Parse basic Cisco:

        show ip route

    Extracts network/prefix information.

    Example:

        C    192.168.1.0/24 is directly connected
        S    192.168.20.0/24 [1/0] via 192.168.1.2
        O    10.10.10.0/24 [110/2] via 192.168.1.3
        S*   0.0.0.0/0 [1/0] via 192.168.1.1
    """

    routes = []

    if not output:
        return routes

    for line in output.splitlines():

        line = line.strip()

        # Network/prefix
        network_match = re.search(
            r"(\d{1,3}(?:\.\d{1,3}){3}/\d{1,2})",
            line
        )

        if not network_match:
            continue

        network = network_match.group(1)

        # Routing code
        code_match = re.match(
            r"^([A-Z*]+)",
            line
        )

        code = (
            code_match.group(1)
            if code_match
            else ""
        )

        # Next hop
        next_hop_match = re.search(
            r"\bvia\s+"
            r"(\d{1,3}(?:\.\d{1,3}){3})",
            line
        )

        next_hop = (
            next_hop_match.group(1)
            if next_hop_match
            else None
        )

        routes.append({
            "network": network,
            "code": code,
            "next_hop": next_hop,
            "raw": line
        })

    return routes


# ============================================================
# PING
# ============================================================

def parse_ping(output):
    """
    Parse basic Cisco/PC ping output.

    Returns whether the ping appears successful.
    """

    if not output:

        return {
            "success": False,
            "packets_sent": 0,
            "packets_received": 0
        }

    sent = 0
    received = 0

    match = re.search(
        r"(\d+)\s+packet[s]?\s+sent.*?"
        r"(\d+)\s+packet[s]?\s+received",
        output,
        re.IGNORECASE
    )

    if match:

        sent = int(match.group(1))
        received = int(match.group(2))

    success = (
        received > 0
    )

    return {
        "success": success,
        "packets_sent": sent,
        "packets_received": received
    }


# ============================================================
# SHOW IP NAT TRANSLATIONS
# ============================================================

def parse_nat_translations(output):
    """
    Parse basic:

        show ip nat translations
    """

    translations = []

    if not output:
        return translations

    for line in output.splitlines():

        line = line.strip()

        # Look for IPv4 addresses
        ips = re.findall(
            r"\d{1,3}(?:\.\d{1,3}){3}",
            line
        )

        if len(ips) >= 2:

            translations.append({
                "inside_local": ips[0],
                "translated_address": ips[1],
                "raw": line
            })

    return translations


# ============================================================
# GENERIC EVIDENCE PARSER
# ============================================================

def parse_evidence(raw_evidence):
    """
    Convert a dictionary containing raw Cisco command
    outputs into structured evidence.

    Expected input:

        {
            "show interfaces status": "...",
            "show vlan brief": "...",
            "show ip interface brief": "...",
            "show ip route": "..."
        }

    Returns one structured evidence dictionary.
    """

    evidence = {}

    # --------------------------------------------------------
    # Interfaces
    # --------------------------------------------------------

    interface_output = raw_evidence.get(
        "show interfaces status",
        ""
    )

    if interface_output:

        evidence["interfaces"] = (
            parse_interface_status(
                interface_output
            )
        )


    # --------------------------------------------------------
    # VLANs
    # --------------------------------------------------------

    vlan_output = raw_evidence.get(
        "show vlan brief",
        ""
    )

    if vlan_output:

        evidence["vlans"] = (
            parse_vlan_brief(
                vlan_output
            )
        )


    # --------------------------------------------------------
    # IP Interfaces
    # --------------------------------------------------------

    ip_interface_output = raw_evidence.get(
        "show ip interface brief",
        ""
    )

    if ip_interface_output:

        evidence["ip_interfaces"] = (
            parse_ip_interface_brief(
                ip_interface_output
            )
        )


    # --------------------------------------------------------
    # Routing
    # --------------------------------------------------------

    route_output = raw_evidence.get(
        "show ip route",
        ""
    )

    if route_output:

        evidence["routes"] = (
            parse_ip_route(
                route_output
            )
        )


    # --------------------------------------------------------
    # Ping
    # --------------------------------------------------------

    ping_output = raw_evidence.get(
        "ping",
        ""
    )

    if ping_output:

        evidence["ping"] = (
            parse_ping(
                ping_output
            )
        )


    # --------------------------------------------------------
    # NAT
    # --------------------------------------------------------

    nat_output = raw_evidence.get(
        "show ip nat translations",
        ""
    )

    if nat_output:

        evidence["nat_translations"] = (
            parse_nat_translations(
                nat_output
            )
        )


    return evidence