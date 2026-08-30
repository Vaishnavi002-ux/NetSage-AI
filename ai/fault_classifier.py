"""
ai/fault_classifier.py

Maps AI diagnosis output to a normalized fault category
and compares it against the deterministic rule result.

The AI returns a free-text 'category' field.
This module normalises that to one of the canonical
concepts used by checker.py.
"""

# Canonical concept names (match checker.py's concept map)
CANONICAL_CONCEPTS = {
    "vlan",
    "gateway",
    "ip",
    "routing",
    "dhcp",
    "dns",
    "acl",
    "nat",
    "wireless",
    "interface",
}


# Synonym map: lowercase AI category → canonical concept
_SYNONYMS = {
    # VLAN
    "vlan": "VLAN",
    "vlan assignment": "VLAN",
    "vlan mismatch": "VLAN",
    "inter-vlan": "VLAN",
    "inter-vlan routing": "VLAN",
    "trunk": "VLAN",

    # Gateway / IP
    "gateway": "Gateway",
    "default gateway": "Gateway",
    "gateway mismatch": "Gateway",
    "ip": "IP",
    "ip addressing": "IP",
    "ip address": "IP",
    "ip/gateway": "Gateway",
    "ip / gateway": "Gateway",
    "ip addressing/gateway": "Gateway",

    # Routing
    "routing": "Routing",
    "static routing": "Routing",
    "routing protocol": "Routing",
    "ospf": "Routing",
    "rip": "Routing",
    "eigrp": "Routing",
    "missing route": "Routing",
    "default route": "Routing",

    # DHCP
    "dhcp": "DHCP",
    "dhcp failure": "DHCP",
    "dhcp pool": "DHCP",

    # DNS
    "dns": "DNS",
    "dns resolution": "DNS",
    "dns reachability": "DNS",

    # ACL
    "acl": "ACL",
    "access control list": "ACL",
    "access list": "ACL",

    # NAT
    "nat": "NAT",
    "nat translation": "NAT",
    "nat configuration": "NAT",

    # Wireless
    "wireless": "Wireless",
    "wifi": "Wireless",
    "wi-fi": "Wireless",
    "ssid": "Wireless",
    "wireless acl": "Wireless",
    "wireless dhcp": "Wireless",

    # Interface
    "interface": "Interface",
    "interface status": "Interface",
}


def classify_ai_fault(ai_result):
    """
    Normalise the AI's 'category' field to a canonical concept.

    Parameters
    ----------
    ai_result : dict
        Parsed Gemini response dict (from response_parser.parse_response).

    Returns
    -------
    str
        One of: VLAN, Gateway, IP, Routing, DHCP, DNS, ACL, NAT,
        Wireless, Interface, or "UNKNOWN".
    """

    if not ai_result:
        return "UNKNOWN"

    raw_category = str(
        ai_result.get("category", "")
    ).strip().lower()

    if not raw_category:
        return "UNKNOWN"

    # Direct lookup
    if raw_category in _SYNONYMS:
        return _SYNONYMS[raw_category]

    # Partial match — check if a known key is a substring
    for key, canonical in _SYNONYMS.items():
        if key in raw_category or raw_category in key:
            return canonical

    return "UNKNOWN"


def compare_fault_categories(ai_category, rule_category):
    """
    Compare the AI fault category against the case's rule category.

    Parameters
    ----------
    ai_category : str
        Normalised AI fault category from classify_ai_fault().
    rule_category : str
        The 'concept' column value from cases.csv.

    Returns
    -------
    str
        "AGREE" | "DISAGREE" | "UNKNOWN"
    """

    if not ai_category or ai_category == "UNKNOWN":
        return "UNKNOWN"

    if not rule_category:
        return "UNKNOWN"

    # Normalise both to lowercase for comparison
    ai_norm = ai_category.strip().lower()
    rule_norm = rule_category.strip().lower()

    if ai_norm == rule_norm:
        return "AGREE"

    # Handle near-synonyms (gateway vs ip)
    gateway_synonyms = {"gateway", "ip", "ip addressing"}
    if ai_norm in gateway_synonyms and rule_norm in gateway_synonyms:
        return "AGREE"

    return "DISAGREE"
