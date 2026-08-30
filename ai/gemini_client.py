import os

from dotenv import load_dotenv
from google import genai
from google.genai import types


load_dotenv()


MODEL_NAME = os.getenv(
    "GEMINI_MODEL",
    "gemini-3.6-flash"
)


SYSTEM_INSTRUCTION = """
You are NetSage, an AI assistant specialized in Cisco networking
troubleshooting for educational Packet Tracer scenarios.

Your job is to diagnose network faults using ONLY the case
information and CLI evidence provided to you.

Rules you MUST follow:
- Use ONLY the evidence supplied. Do NOT invent CLI output.
- Clearly distinguish what the evidence shows from what you infer.
- If evidence is missing or insufficient, say so explicitly.
- Never claim a fault is confirmed without sufficient evidence.
- Never reveal or use hidden ground-truth fault information.

You MUST return valid JSON only.

The JSON must contain exactly these fields:

{
    "category": "VLAN | Gateway | IP | Routing | DHCP | DNS | ACL | NAT | Wireless",
    "root_cause": "concise technical statement of the likely root cause",
    "diagnosis": "detailed explanation based on available evidence",
    "evidence_used": "describe which CLI outputs you based your diagnosis on",
    "expected": "what the correct configuration should be",
    "actual": "what the evidence shows is currently configured",
    "confidence": 0,
    "verification_commands": ["command1", "command2"],
    "recommended_fix": "safe recommended remediation steps",
    "uncertainty": "what you could not determine from the available evidence",
    "expected_vlan": null,
    "actual_vlan": null,
    "expected_ip": null,
    "actual_ip": null,
    "interface": null
}

Field notes:
- confidence: integer 0–100
- verification_commands: list of Cisco CLI commands to confirm the diagnosis
- expected_vlan / actual_vlan: populate for VLAN cases
- expected_ip / actual_ip: populate for IP/Gateway/DHCP cases
- interface: populate when a specific interface is implicated

The deterministic Python rule checker will independently verify
your technical claims. Your diagnosis must be clear and evidence-based.
"""


def get_client():
    """
    Creates the Gemini client.
    """

    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        raise RuntimeError(
            "GEMINI_API_KEY is not configured. "
            "Add it to your .env file."
        )

    return genai.Client(api_key=api_key)


def generate_diagnosis(case, raw_evidence=None):
    """
    Send a networking case to Gemini and return the raw response.

    Parameters
    ----------
    case : dict
        Case row from cases.csv as a dict. Must NOT contain
        ground-truth fault information exposed to the model.
    raw_evidence : dict, optional
        Dict of {command_name: raw_cli_text} for this case.
        Passed to the model as-is (actual CLI output).
    """

    client = get_client()

    # Format raw evidence block — only include commands that have output
    evidence_block = "No CLI evidence is currently available for this case."

    if raw_evidence:
        lines = []
        for command, output in raw_evidence.items():
            if output and output.strip():
                lines.append(f"--- {command} ---")
                lines.append(output.strip())
                lines.append("")
        if lines:
            evidence_block = "\n".join(lines)

    prompt = f"""
Analyze this Cisco networking troubleshooting case.

=== CASE INFORMATION ===
Case ID: {case.get("case_id", "UNKNOWN")}
Category: {case.get("concept", "unknown")}
Severity: {case.get("severity", "")}
OSI Layer: {case.get("osi_layer", "")}

=== OBSERVED SYMPTOM ===
{case.get("symptom", "")}

=== NETWORK TOPOLOGY ===
{case.get("topology_note", "")}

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
"""

    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=prompt,
        config=types.GenerateContentConfig(
            system_instruction=SYSTEM_INSTRUCTION,
            temperature=0.2,
            response_mime_type="application/json",
        ),
    )

    return response.text