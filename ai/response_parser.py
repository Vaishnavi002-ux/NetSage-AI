import json
import re


def _clean_json_text(text):
    """
    Removes Markdown JSON fences if Gemini returns them.
    """

    if not text:
        return ""

    text = str(text).strip()

    if text.startswith("```"):
        text = re.sub(
            r"^```(?:json)?\s*",
            "",
            text,
            flags=re.IGNORECASE
        )

        text = re.sub(
            r"\s*```$",
            "",
            text
        )

    return text.strip()


def parse_response(response_text):
    """
    Parse Gemini JSON response.
    """

    if response_text is None:
        return {
            "parse_success": False,
            "error": "Empty Gemini response."
        }

    cleaned = _clean_json_text(response_text)

    try:
        data = json.loads(cleaned)
    except json.JSONDecodeError as exc:
        return {
            "parse_success": False,
            "error": f"Invalid JSON from Gemini: {exc}",
            "raw_response": response_text
        }

    if not isinstance(data, dict):
        return {
            "parse_success": False,
            "error": "Gemini response is not a JSON object.",
            "raw_response": response_text
        }

    data["parse_success"] = True

    return data