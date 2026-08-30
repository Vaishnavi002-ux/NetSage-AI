from rule_checker.evidence_parser import (
    parse_evidence
)

from rule_checker.checker import (
    check_case
)


# ============================================================
# CASE
# ============================================================

case = {
    "case_id": "C001",
    "concept": "VLAN",
    "expected_vlan": 20
}


# ============================================================
# RAW CISCO OUTPUT
# ============================================================

raw_evidence = {

    "show interfaces status": """
Switch#show interfaces status

Port      Name       Status       Vlan
Fa0/1     PC1        connected    10
Fa0/2     PC2        connected    20
"""
}


# ============================================================
# STEP 1
# PARSE RAW OUTPUT
# ============================================================

parsed_evidence = parse_evidence(
    raw_evidence
)


# ============================================================
# STEP 2
# RUN RULE CHECKER
# ============================================================

result = check_case(
    case,
    parsed_evidence
)


# ============================================================
# DISPLAY
# ============================================================

print("\n======================================")
print("NETSAGE EVIDENCE → RULE PIPELINE")
print("======================================")

print("\nParsed Evidence:")
print(parsed_evidence)

print("\nRule Result:")
print(result)