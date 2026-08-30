# Example 1 — VLAN Wrong Assignment (C001)

## Case

| Field | Value |
|---|---|
| Case ID | C001 |
| Category | VLAN |
| Severity | High |
| Symptom | PC in VLAN 20 cannot communicate with another VLAN 20 host |
| Topology | PC → SW1 → VLAN 20 hosts |

## CLI Evidence

```
--- show interfaces status ---
Port      Name       Status       Vlan
Fa0/1     PC-A       connected    10
Fa0/2     PC-B       connected    20

--- show vlan brief ---
VLAN Name                             Status    Ports
1    default                          active    Fa0/5
10   HR                               active    Fa0/1
20   SALES                            active    Fa0/2
```

## Expected AI Diagnosis

```json
{
  "category": "VLAN",
  "root_cause": "Port Fa0/1 (PC-A) is assigned to VLAN 10 instead of VLAN 20.",
  "diagnosis": "The 'show interfaces status' output shows Fa0/1 (PC-A) in VLAN 10. VLAN 20 exists and is active. Since PC-A is in VLAN 10, it cannot communicate with VLAN 20 hosts at Layer 2.",
  "evidence_used": "show interfaces status (Fa0/1 → VLAN 10), show vlan brief (VLAN 20 active)",
  "expected": "Fa0/1 assigned to VLAN 20",
  "actual": "Fa0/1 assigned to VLAN 10",
  "confidence": 90,
  "verification_commands": ["show vlan brief", "show interfaces Fa0/1 switchport"],
  "recommended_fix": "SW1(config)# interface Fa0/1\nSW1(config-if)# switchport access vlan 20",
  "uncertainty": "Intended VLAN for Fa0/1 should be confirmed from network documentation.",
  "expected_vlan": 20,
  "actual_vlan": 10,
  "expected_ip": null,
  "actual_ip": null,
  "interface": "Fa0/1"
}
```

## Rule Checker Result

```
FAIL — VLAN Assignment:
  Expected VLAN: 20
  Actual VLAN:   10 (Fa0/1)
```

## AI vs Rule Comparison

- AI category: VLAN | Rule category: VLAN → **AGREE**
- Human review not required (both systems agree)
