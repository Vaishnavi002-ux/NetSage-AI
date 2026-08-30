import re


def normalize_output(output):
    """
    Normalize Cisco IOS command output for parsing.
    """

    if output is None:
        return ""

    return str(output).replace("\r\n", "\n").replace("\r", "\n")


def parse_show_ip_interface_brief(output):
    """
    Parse:

        show ip interface brief

    Example:

        Interface              IP-Address      OK? Method Status
        GigabitEthernet0/0     192.168.1.1     YES manual up
        GigabitEthernet0/1     unassigned      YES unset  administratively down

    Returns a list of dictionaries.
    """

    output = normalize_output(output)

    interfaces = []

    pattern = re.compile(
        r"^\s*(\S+)\s+"
        r"(\S+)\s+"
        r"(YES|NO)\s+"
        r"(\S+)\s+"
        r"(.+?)\s+"
        r"(\S+)\s*$",
        re.IGNORECASE,
    )

    for line in output.splitlines():

        match = pattern.match(line)

        if not match:
            continue

        interface = match.group(1)
        ip_address = match.group(2)
        ok = match.group(3)
        method = match.group(4)
        status = match.group(5).strip()
        protocol = match.group(6)

        interfaces.append({
            "interface": interface,
            "ip_address": ip_address,
            "ok": ok,
            "method": method,
            "status": status,
            "protocol": protocol,
        })

    return interfaces


def parse_show_interfaces_status(output):
    """
    Parse:

        show interfaces status

    Example:

        Port      Name      Status       Vlan
        Fa0/1               connected    20
        Fa0/2               notconnect   10

    """

    output = normalize_output(output)

    interfaces = []

    pattern = re.compile(
        r"^\s*(\S+)\s+"
        r"(.*?)\s+"
        r"(connected|notconnect|disabled|err-disabled|inactive)\s+"
        r"(\S+)",
        re.IGNORECASE,
    )

    for line in output.splitlines():

        match = pattern.match(line)

        if not match:
            continue

        interface = match.group(1)
        name = match.group(2).strip()
        status = match.group(3)
        vlan = match.group(4)

        interfaces.append({
            "interface": interface,
            "name": name,
            "status": status,
            "vlan": vlan,
        })

    return interfaces


def parse_show_vlan_brief(output):
    """
    Parse:

        show vlan brief

    Example:

        VLAN Name                             Status    Ports
        1    default                          active    Fa0/1 Fa0/2
        20   USERS                            active    Fa0/3 Fa0/4

    """

    output = normalize_output(output)

    vlans = []

    pattern = re.compile(
        r"^\s*(\d+)\s+"
        r"(.+?)\s+"
        r"(active|suspend|act/unsup)\s*"
        r"(.*)$",
        re.IGNORECASE,
    )

    for line in output.splitlines():

        match = pattern.match(line)

        if not match:
            continue

        vlan_id = int(match.group(1))
        name = match.group(2).strip()
        status = match.group(3)
        ports = match.group(4).strip()

        port_list = []

        if ports:
            port_list = [
                port.strip()
                for port in re.split(r"\s+", ports)
                if port.strip()
            ]

        vlans.append({
            "vlan_id": vlan_id,
            "name": name,
            "status": status,
            "ports": port_list,
        })

    return vlans


def parse_show_ip_route(output):
    """
    Parse common IPv4 routes from:

        show ip route

    Example:

        C    192.168.1.0/24 is directly connected, GigabitEthernet0/0
        S    10.10.10.0/24 [1/0] via 192.168.1.2
        O    172.16.0.0/16 [110/2] via 192.168.1.2

    """

    output = normalize_output(output)

    routes = []

    pattern = re.compile(
        r"^\s*([A-Z*]+)\s+"
        r"(\d+\.\d+\.\d+\.\d+/\d+)"
        r"(?:\s+\[([^\]]+)\])?"
        r"(?:\s+via\s+(\d+\.\d+\.\d+\.\d+))?"
        r"(?:.*?,\s*(\S+))?",
        re.IGNORECASE,
    )

    for line in output.splitlines():

        match = pattern.match(line)

        if not match:
            continue

        protocol = match.group(1)
        network = match.group(2)
        metric = match.group(3)
        next_hop = match.group(4)
        interface = match.group(5)

        routes.append({
            "protocol": protocol,
            "network": network,
            "metric": metric,
            "next_hop": next_hop,
            "interface": interface,
        })

    return routes


def parse_show_interfaces_switchport(output):
    """
    Parse selected fields from:

        show interfaces <interface> switchport
    """

    output = normalize_output(output)

    result = {}

    patterns = {
        "administrative_mode":
            r"Administrative Mode:\s*(.+)",

        "operational_mode":
            r"Operational Mode:\s*(.+)",

        "access_vlan":
            r"Access Mode VLAN:\s*(\d+)",

        "native_vlan":
            r"Trunking Native Mode VLAN:\s*(\d+)",

        "voice_vlan":
            r"Voice VLAN:\s*(\d+)",
    }

    for field, pattern in patterns.items():

        match = re.search(
            pattern,
            output,
            re.IGNORECASE,
        )

        if match:
            value = match.group(1).strip()

            if value.isdigit():
                value = int(value)

            result[field] = value

    return result


def parse_cisco_output(command, output):
    """
    Generic dispatcher.

    Example:

        parse_cisco_output(
            "show vlan brief",
            output
        )
    """

    command = command.lower().strip()

    if command.startswith("show ip interface brief"):
        return parse_show_ip_interface_brief(output)

    if command.startswith("show interfaces status"):
        return parse_show_interfaces_status(output)

    if command.startswith("show vlan brief"):
        return parse_show_vlan_brief(output)

    if command.startswith("show ip route"):
        return parse_show_ip_route(output)

    if command.endswith("switchport"):
        return parse_show_interfaces_switchport(output)

    return {
        "raw_output": normalize_output(output),
        "parsed": False,
    }