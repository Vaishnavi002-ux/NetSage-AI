"""
data/evidence_manager.py

Evidence management layer for NetSage-AI.

Responsibilities:
- Locate evidence files for a given case
- Load raw CLI text outputs from disk
- Map filenames to Cisco command names
- Pass raw outputs to parse_evidence()
- Return structured evidence dicts
- Gracefully handle missing evidence (never raise, never fabricate)

Evidence directory layout:

    data/evidence/
        C001/
            show_vlan_brief.txt
            show_interfaces_status.txt
        C002/
            show_vlan_brief.txt
        ...
        C030/
            ...

File-name → command-name mapping
---------------------------------
show_vlan_brief.txt          → "show vlan brief"
show_interfaces_status.txt   → "show interfaces status"
show_ip_interface_brief.txt  → "show ip interface brief"
show_ip_route.txt            → "show ip route"
ping.txt                     → "ping"
show_ip_nat_translations.txt → "show ip nat translations"
show_access_lists.txt        → "show access-lists"
show_running_config.txt      → "show running-config"
"""

import os

from rule_checker.evidence_parser import parse_evidence as _parse_evidence


# ============================================================
# PATHS
# ============================================================

_EVIDENCE_ROOT = os.path.join(
    os.path.dirname(__file__),
    "evidence"
)


# ============================================================
# FILENAME → COMMAND NAME MAP
# ============================================================

_FILENAME_TO_COMMAND = {
    "show_vlan_brief.txt":          "show vlan brief",
    "show_interfaces_status.txt":   "show interfaces status",
    "show_ip_interface_brief.txt":  "show ip interface brief",
    "show_ip_route.txt":            "show ip route",
    "ping.txt":                     "ping",
    "show_ip_nat_translations.txt": "show ip nat translations",
    "show_access_lists.txt":        "show access-lists",
    "show_running_config.txt":      "show running-config",
}


# ============================================================
# PUBLIC API
# ============================================================

def get_evidence_dir(case_id):
    """
    Return the absolute path to the evidence directory for a case.
    The directory may or may not exist.
    """
    return os.path.join(_EVIDENCE_ROOT, str(case_id))


def list_evidence_files(case_id):
    """
    List all known evidence .txt files that exist for a case.

    Returns
    -------
    list of str
        Absolute paths to existing evidence files.
        Empty list if the case directory does not exist or
        contains no recognised files.
    """

    evidence_dir = get_evidence_dir(case_id)

    if not os.path.isdir(evidence_dir):
        return []

    found = []

    for filename in _FILENAME_TO_COMMAND:
        full_path = os.path.join(evidence_dir, filename)
        if os.path.isfile(full_path):
            found.append(full_path)

    return found


def load_raw_evidence(case_id):
    """
    Load all available evidence files for a case.

    Returns
    -------
    dict
        { "show vlan brief": "<raw text>", ... }
        Empty dict if no evidence is available.
    """

    evidence_dir = get_evidence_dir(case_id)

    if not os.path.isdir(evidence_dir):
        return {}

    raw = {}

    for filename, command_name in _FILENAME_TO_COMMAND.items():
        full_path = os.path.join(evidence_dir, filename)

        if not os.path.isfile(full_path):
            continue

        try:
            with open(full_path, "r", encoding="utf-8") as fh:
                text = fh.read()

            if text.strip():
                raw[command_name] = text

        except OSError:
            # Skip unreadable files gracefully
            pass

    return raw


def get_evidence_for_case(case_id):
    """
    Load raw CLI evidence and parse it into structured form.

    Returns
    -------
    dict
        Structured evidence dict as returned by parse_evidence().
        Empty dict if no evidence is available.
    """

    raw = load_raw_evidence(case_id)

    if not raw:
        return {}

    try:
        return _parse_evidence(raw)
    except Exception:
        return {}


def get_evidence_status(case_id):
    """
    Return a summary of evidence availability for a case.

    Returns
    -------
    dict with keys:
        status      "available" | "missing"
        file_count  int
        files       list of str (basenames)
        case_id     str
    """

    files = list_evidence_files(case_id)

    return {
        "case_id": str(case_id),
        "status": "available" if files else "missing",
        "file_count": len(files),
        "files": [os.path.basename(f) for f in files]
    }
