# NetSage AI — Diagnosis Prompt Template

This is the template used to construct the prompt sent to Gemini
for each troubleshooting case.

---

```
Analyze this Cisco networking troubleshooting case.

=== CASE INFORMATION ===
Case ID: {case_id}
Category: {concept}
Severity: {severity}
OSI Layer: {osi_layer}

=== OBSERVED SYMPTOM ===
{symptom}

=== NETWORK TOPOLOGY ===
{topology_note}

=== CLI EVIDENCE ===
{evidence_block}

IMPORTANT INSTRUCTIONS:
- Base your diagnosis ONLY on the information above.
- Do NOT invent CLI output that was not provided.
- If the evidence is insufficient, state that clearly in the
  'uncertainty' field.
- Do NOT use any knowledge of the expected fault beyond what
  the evidence shows.

Return ONLY valid JSON.
```

---

## Field Notes

| Placeholder | Source |
|---|---|
| `case_id` | `cases.csv` → `case_id` column |
| `concept` | `cases.csv` → `concept` column |
| `severity` | `cases.csv` → `severity` column |
| `osi_layer` | `cases.csv` → `osi_layer` column |
| `symptom` | `cases.csv` → `symptom` column |
| `topology_note` | `cases.csv` → `topology_note` column |
| `evidence_block` | Loaded from `data/evidence/{case_id}/` |

## Fields NOT Passed to Gemini (ground truth)

- `expected_fault`
- `fault_type`
- `packet_tracer_status`
- `ai_status`
- `human_review`

## Expected JSON Response Schema

```json
{
  "category": "VLAN | Gateway | IP | Routing | DHCP | DNS | ACL | NAT | Wireless",
  "root_cause": "concise technical statement",
  "diagnosis": "detailed explanation based on evidence",
  "evidence_used": "which CLI outputs were used",
  "expected": "what the correct configuration should be",
  "actual": "what the evidence shows",
  "confidence": 0,
  "verification_commands": ["cmd1", "cmd2"],
  "recommended_fix": "safe IOS remediation steps",
  "uncertainty": "what could not be determined from available evidence",
  "expected_vlan": null,
  "actual_vlan": null,
  "expected_ip": null,
  "actual_ip": null,
  "interface": null
}
```
