from ai.comparison import (
    compare_ai_and_rules,
    build_combined_result
)


# ============================================================
# TEST CASE
# ============================================================

case = {
    "case_id": "C001",
    "concept": "VLAN"
}


# ============================================================
# SIMULATED AI RESULT
# ============================================================

ai_result = {
    "root_cause": (
        "The switch access port is assigned "
        "to the incorrect VLAN."
    ),
    "evidence": (
        "The affected PC should be in VLAN 20."
    ),
    "confidence": "High",
    "verification_command": (
        "show vlan brief"
    ),
    "recommended_fix": (
        "Assign the affected switch port "
        "to VLAN 20."
    ),
    "uncertainty": (
        "The exact interface must be verified."
    )
}


# ============================================================
# RULE RESULT
# ============================================================

rule_result = {
    "status": "FAIL",
    "concept": "VLAN",
    "message": "2 deterministic check(s) performed.",
    "checks": [
        {
            "check": "VLAN Assignment",
            "status": "FAIL",
            "expected": 20,
            "actual": 10,
            "severity": "ERROR"
        }
    ]
}


# ============================================================
# COMPARE
# ============================================================

comparison = compare_ai_and_rules(
    ai_result,
    rule_result
)


print("\n================================")
print("NETSAGE AI + RULE COMPARISON")
print("================================")

print("\nComparison:")
print(comparison)


# ============================================================
# COMBINED RESULT
# ============================================================

combined = build_combined_result(
    case,
    ai_result,
    rule_result
)


print("\nCombined Result:")
print(combined)