"""
NetSage-AI Pipeline Orchestrator.

Provides:
    load_case(case_id)  -- load one case row from cases.csv
    run_case(case_id)   -- full end-to-end pipeline for one case
"""

import os

import pandas as pd

from ai.diagnosis import diagnose_case
from ai.response_parser import parse_response
from ai.fault_classifier import classify_ai_fault, compare_fault_categories
from ai.comparison import build_combined_result
from rule_checker.checker import check_case
from rule_checker.evidence_parser import parse_evidence
from data.evidence_manager import get_evidence_for_case, load_raw_evidence


# ============================================================
# PATHS
# ============================================================

DATA_PATH = os.path.join(
    os.path.dirname(__file__),
    "data", "processed", "cases.csv"
)


# ============================================================
# CASE LOADER
# ============================================================

def load_case(case_id):
    """
    Load one case from cases.csv by case_id.

    Returns a dict with the case fields, or None if not found.
    """

    try:
        cases = pd.read_csv(DATA_PATH)
    except FileNotFoundError:
        return {
            "error": f"Dataset not found: {DATA_PATH}"
        }

    rows = cases[cases["case_id"] == case_id]

    if rows.empty:
        return {
            "error": f"Case '{case_id}' not found in dataset."
        }

    return rows.iloc[0].to_dict()


def load_all_cases():
    """
    Load the full cases.csv and return as a list of dicts.
    """

    try:
        cases = pd.read_csv(DATA_PATH)
        return cases.to_dict(orient="records")
    except FileNotFoundError:
        return []


# ============================================================
# FULL CASE PIPELINE
# ============================================================

def run_case(case_id):
    """
    Execute the complete NetSage-AI pipeline for one case.

    Steps:
        1.  Load case from cases.csv
        2.  Load raw CLI evidence
        3.  Parse evidence into structured form
        4.  Run deterministic rule checker
        5.  Run Gemini AI diagnosis (with evidence, no ground truth)
        6.  Parse Gemini response
        7.  Classify AI fault category
        8.  Compare AI vs deterministic results
        9.  Return unified result dict

    Returns
    -------
    dict with keys:
        success         bool
        case_id         str
        case            dict  (case metadata)
        raw_evidence    dict  ({command: text})
        evidence        dict  (structured parsed evidence)
        evidence_status str   ("available" | "missing")
        rule_result     dict  (checker output)
        ai_raw          str   (raw Gemini JSON string)
        ai_result       dict  (parsed Gemini output)
        ai_fault        str   (classified fault category)
        comparison      dict  (agreement analysis)
        error           str   (only present on failure)
        stage           str   (stage where failure occurred)
    """

    # ----------------------------------------------------------
    # STEP 1 — Load case
    # ----------------------------------------------------------

    case = load_case(case_id)

    if "error" in case:
        return {
            "success": False,
            "case_id": case_id,
            "stage": "case_load",
            "error": case["error"]
        }

    # ----------------------------------------------------------
    # STEP 2 — Load raw CLI evidence
    # ----------------------------------------------------------

    raw_evidence = load_raw_evidence(case_id)
    evidence_status = "available" if raw_evidence else "missing"

    # ----------------------------------------------------------
    # STEP 3 — Parse evidence into structured form
    # ----------------------------------------------------------

    evidence = {}

    if raw_evidence:
        try:
            evidence = parse_evidence(raw_evidence)
        except Exception as exc:
            evidence = {}

    # ----------------------------------------------------------
    # STEP 4 — Deterministic rule checker
    #
    # Pass the case (no ground-truth columns needed by checker)
    # and structured evidence.
    # ----------------------------------------------------------

    try:
        rule_result = check_case(case, evidence)
    except Exception as exc:
        rule_result = {
            "status": "ERROR",
            "concept": case.get("concept", "UNKNOWN"),
            "message": f"Rule checker raised an exception: {exc}",
            "checks": []
        }

    # ----------------------------------------------------------
    # STEP 5 — Gemini AI diagnosis
    #
    # IMPORTANT: we pass the case dict (which contains symptom,
    # topology, concept, severity, osi_layer) and the raw CLI
    # evidence.  We deliberately do NOT pass expected_fault or
    # any ground-truth information.
    # ----------------------------------------------------------

    # Build a safe case dict — strip ground-truth fields
    safe_case = {
        "case_id": case.get("case_id"),
        "concept": case.get("concept"),
        "severity": case.get("severity"),
        "symptom": case.get("symptom"),
        "topology_note": case.get("topology_note"),
        "osi_layer": case.get("osi_layer"),
        "fault_type": case.get("fault_type"),
        # evidence_commands shown as a hint of what to look at
        "evidence_commands": case.get("evidence_commands"),
    }

    try:
        ai_raw = diagnose_case(safe_case, raw_evidence)
    except Exception as exc:
        return {
            "success": False,
            "case_id": case_id,
            "case": case,
            "raw_evidence": raw_evidence,
            "evidence": evidence,
            "evidence_status": evidence_status,
            "rule_result": rule_result,
            "stage": "gemini",
            "error": f"Gemini API call failed: {exc}"
        }

    # ----------------------------------------------------------
    # STEP 6 — Parse Gemini response
    # ----------------------------------------------------------

    ai_result = parse_response(ai_raw)

    if not ai_result.get("parse_success"):
        return {
            "success": False,
            "case_id": case_id,
            "case": case,
            "raw_evidence": raw_evidence,
            "evidence": evidence,
            "evidence_status": evidence_status,
            "rule_result": rule_result,
            "ai_raw": ai_raw,
            "stage": "response_parser",
            "error": ai_result.get("error", "Failed to parse Gemini response")
        }

    # ----------------------------------------------------------
    # STEP 7 — Classify AI fault category
    # ----------------------------------------------------------

    ai_fault = classify_ai_fault(ai_result)

    # ----------------------------------------------------------
    # STEP 8 — Compare AI vs deterministic results
    # ----------------------------------------------------------

    combined = build_combined_result(case, ai_result, rule_result)

    # Enrich comparison with fault-category agreement
    rule_concept = str(case.get("concept", "")).strip()
    combined["comparison"]["ai_fault_category"] = ai_fault
    combined["comparison"]["rule_fault_category"] = rule_concept
    combined["comparison"]["fault_category_agreement"] = compare_fault_categories(
        ai_fault, rule_concept
    )

    # ----------------------------------------------------------
    # STEP 9 — Return unified result
    # ----------------------------------------------------------

    return {
        "success": True,
        "case_id": case_id,
        "case": case,
        "raw_evidence": raw_evidence,
        "evidence": evidence,
        "evidence_status": evidence_status,
        "rule_result": rule_result,
        "ai_raw": ai_raw,
        "ai_result": ai_result,
        "ai_fault": ai_fault,
        "comparison": combined["comparison"]
    }