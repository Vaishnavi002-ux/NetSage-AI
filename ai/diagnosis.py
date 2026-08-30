from ai.gemini_client import generate_diagnosis


def diagnose_case(case, raw_evidence=None):
    """
    Runs Gemini diagnosis for a networking case.

    Parameters
    ----------
    case : dict
        Safe case dict (no ground-truth fields).
    raw_evidence : dict, optional
        {command_name: raw_cli_text} for the case.

    Returns
    -------
    str
        Raw Gemini JSON response text.
    """

    raw_response = generate_diagnosis(case, raw_evidence)

    return raw_response