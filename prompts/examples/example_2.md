# Example 2 — Missing Default Route (C018)

## Case

| Field | Value |
|---|---|
| Case ID | C018 |
| Category | Routing |
| Severity | Medium |
| Symptom | Router reaches local networks but internet/unknown networks fail |
| Topology | LAN → Edge router → ISP |

## CLI Evidence

```
--- show ip route ---
Router#show ip route

C    192.168.1.0/24 is directly connected, GigabitEthernet0/0
C    10.0.0.0/30 is directly connected, Serial0/0/0
```

## Expected AI Diagnosis

```json
{
  "category": "Routing",
  "root_cause": "The routing table has no default route (0.0.0.0/0), so packets destined for unknown networks have no path.",
  "diagnosis": "The 'show ip route' output shows only two directly connected routes. There is no default route (0.0.0.0/0 or S*). Any packet destined for a network not directly connected — including internet destinations — will be dropped.",
  "evidence_used": "show ip route — no default route entry present",
  "expected": "A default route such as 'ip route 0.0.0.0 0.0.0.0 <ISP-gateway>' should exist",
  "actual": "No default route in the routing table",
  "confidence": 88,
  "verification_commands": ["show ip route", "show running-config | include ip route"],
  "recommended_fix": "Router(config)# ip route 0.0.0.0 0.0.0.0 10.0.0.2",
  "uncertainty": "The ISP gateway IP address must be confirmed. The interface to the ISP must be verified as up/up.",
  "expected_vlan": null,
  "actual_vlan": null,
  "expected_ip": null,
  "actual_ip": null,
  "interface": null
}
```

## Rule Checker Result

```
FAIL — Default Route check:
  Expected: 0.0.0.0/0 present in routing table
  Actual:   0.0.0.0/0 not found
```

## AI vs Rule Comparison

- AI category: Routing | Rule category: Routing → **AGREE**
- Both systems agree: missing default route
