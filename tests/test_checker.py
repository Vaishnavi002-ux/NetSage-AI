import pandas as pd

from rule_checker.checker import check_case


# ============================================================
# LOAD CASE
# ============================================================

cases = pd.read_csv(
    "data/processed/cases.csv"
)

case_row = cases[
    cases["case_id"] == "C001"
].iloc[0]


# Convert pandas Series into dictionary
case = case_row.to_dict()


# ============================================================
# DEVELOPMENT GROUND TRUTH
# ============================================================

# C001 is currently being tested as VLAN 20.
case["expected_vlan"] = 20


# ============================================================
# PARSED EVIDENCE
# ============================================================

evidence = {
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


# ============================================================
# RUN CHECKER
# ============================================================

result = check_case(
    case,
    evidence
)


# ============================================================
# DISPLAY RESULT
# ============================================================

print("\n==============================")
print("NETSAGE RULE CHECKER")
print("==============================")

print("\nOverall Status:")
print(result["status"])

print("\nMessage:")
print(result["message"])

print("\nIndividual Checks:")

for check in result["checks"]:

    print(
        f"\nInterface: "
        f"{check.get('interface', 'Unknown')}"
    )

    print(
        f"Status: {check['status']}"
    )

    print(
        f"Expected VLAN: "
        f"{check.get('expected')}"
    )

    print(
        f"Actual VLAN: "
        f"{check.get('actual')}"
    )

    print(
        f"Message: "
        f"{check['message']}"
    )