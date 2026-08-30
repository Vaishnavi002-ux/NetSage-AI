"""
Manual smoke test: verify Gemini connectivity with a real API call.

Run from the project root:
    .venv\Scripts\python.exe tests/test_gemini.py
"""

from ai.gemini_client import generate_diagnosis


# Minimal case using actual CSV column names
case = {
    "case_id": "C001",
    "concept": "VLAN",
    "severity": "High",
    "symptom": "PC in VLAN 20 cannot communicate with another VLAN 20 host",
    "topology_note": "PC → SW1 → VLAN 20 hosts",
    "osi_layer": "Layer 2"
}

raw_evidence = {
    "show interfaces status": (
        "Port      Name       Status       Vlan\n"
        "Fa0/1     PC1        connected    10\n"
        "Fa0/2     PC2        connected    20\n"
    )
}

response = generate_diagnosis(case, raw_evidence)

print("\n===== GEMINI RAW RESPONSE =====\n")
print(response)