import re

SUSPICIOUS_KEYWORDS = [
    "eval(",
    "document.write(",
    "atob(",
    "unescape(",
    "window.location",
    "setTimeout(",
    "setInterval("
]


def is_obfuscated(js_code):
    
    if len(js_code) > 500:
        encoded_pattern = r"[A-Za-z0-9+/=]{100,}"
        if re.search(encoded_pattern, js_code):
            return True
    return False


def analyze_script(script_info):
    js_code = script_info["content"]

    issues_found = []
    risk_score = 0

    for keyword in SUSPICIOUS_KEYWORDS:
        if keyword in js_code:  # more natural than regex here
            issues_found.append(f"Uses risky function: {keyword}")
            risk_score += 2

    
    if is_obfuscated(js_code):
        issues_found.append("Script appears obfuscated (possibly hiding intent)")
        risk_score += 3

    if risk_score >= 6:
        risk_level = "HIGH"
    elif risk_score >= 3:
        risk_level = "MEDIUM"
    else:
        risk_level = "LOW"

    return {
        "source": script_info["source"],
        "risk": risk_level,
        "score": risk_score,
        "findings": issues_found
    }