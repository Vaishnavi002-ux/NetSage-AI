# Example 3 — NAT Inside/Outside Not Configured (C025)

## Case

| Field | Value |
|---|---|
| Case ID | C025 |
| Category | NAT |
| Severity | High |
| Symptom | LAN clients cannot access the outside network but the router can |
| Topology | LAN → Edge router → ISP |

## CLI Evidence

```
--- show ip nat translations ---
Router#show ip nat translations

Pro  Inside global      Inside local       Outside local      Outside global
--- No translations ---

--- show ip route ---
Router#show ip route

C    192.168.1.0/24 is directly connected, GigabitEthernet0/0
C    203.0.113.0/30 is directly connected, GigabitEthernet0/1
S*   0.0.0.0/0 [1/0] via 203.0.113.1
```

## Expected AI Diagnosis

```json
{
  "category": "NAT",
  "root_cause": "No NAT translations are being created, indicating that NAT is not correctly configured or traffic is not matching the NAT rule.",
  "diagnosis": "The 'show ip nat translations' output shows no active translations. The routing table shows a default route to the ISP is present. The most likely cause is that NAT inside/outside interface assignments are missing, or the NAT ACL/pool does not match LAN traffic.",
  "evidence_used": "show ip nat translations (empty), show ip route (default route exists)",
  "expected": "NAT translations present for LAN hosts (192.168.1.0/24) to ISP global address",
  "actual": "No NAT translations present",
  "confidence": 75,
  "verification_commands": [
    "show ip nat translations",
    "show running-config | include nat",
    "show ip interface GigabitEthernet0/0"
  ],
  "recommended_fix": "Router(config)# interface GigabitEthernet0/0\nRouter(config-if)# ip nat inside\nRouter(config)# interface GigabitEthernet0/1\nRouter(config-if)# ip nat outside\nRouter(config)# access-list 1 permit 192.168.1.0 0.0.0.255\nRouter(config)# ip nat inside source list 1 interface GigabitEthernet0/1 overload",
  "uncertainty": "Cannot confirm whether NAT is partially configured (inside/outside assigned without ACL, or ACL present without interface assignments) without 'show running-config'. Further verification is needed.",
  "expected_vlan": null,
  "actual_vlan": null,
  "expected_ip": null,
  "actual_ip": null,
  "interface": null
}
```

## Rule Checker Result

```
INSUFFICIENT_EVIDENCE — NAT Translation check:
  inside_local and translated_address not found in parsed evidence.
```

## AI vs Rule Comparison

- AI category: NAT | Rule category: NAT → **AGREE** (on category)
- Rule status: INSUFFICIENT_EVIDENCE → comparison result: UNKNOWN
- Human review recommended to validate the AI diagnosis manually
