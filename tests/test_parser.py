"""
Manual smoke test: verify JSON response parsing.

Run from the project root:
    .venv\Scripts\python.exe tests/test_parser.py
"""

from ai.response_parser import parse_response


# Simulate the JSON that Gemini would return
sample_response = """{
    "category": "VLAN",
    "root_cause": "The switch access port Fa0/1 is assigned to VLAN 10 instead of VLAN 20.",
    "diagnosis": "Based on 'show interfaces status', port Fa0/1 (PC1) is in VLAN 10. The host should be in VLAN 20.",
    "evidence_used": "show interfaces status output showing Fa0/1 connected in VLAN 10",
    "expected": "Port Fa0/1 assigned to VLAN 20",
    "actual": "Port Fa0/1 assigned to VLAN 10",
    "confidence": 85,
    "verification_commands": ["show vlan brief", "show interfaces status"],
    "recommended_fix": "SW1(config)# interface Fa0/1\\nSW1(config-if)# switchport access vlan 20",
    "uncertainty": "The exact VLAN ID required must be confirmed from topology documentation.",
    "expected_vlan": 20,
    "actual_vlan": 10,
    "expected_ip": null,
    "actual_ip": null,
    "interface": "Fa0/1"
}"""


result = parse_response(sample_response)


print("\n===== PARSED RESPONSE =====\n")

for field, value in result.items():

    print(f"{field}:")
    print(value)
    print()