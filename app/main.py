def analyze_log(log: str) -> dict:
    """
    Analyze a pipeline log and identify a likely failure category.
    """

    log_lower = log.lower()

    patterns = {
        "Dependency": [
            "module not found",
            "no matching distribution",
            "package not found",
            "npm install",
            "pip install",
        ],
        "Authentication": [
            "authentication failed",
            "unauthorized",
            "access denied",
            "invalid token",
            "401",
            "403",
        ],
        "Network": [
            "connection timed out",
            "connection refused",
            "network unreachable",
            "dns",
            "timeout",
        ],
        "Build": [
            "build failed",
            "compilation failed",
            "compile error",
            "build error",
        ],
    }

    for category, keywords in patterns.items():
        for keyword in keywords:
            if keyword in log_lower:
                return {
                    "category": category,
                    "matched_pattern": keyword,
                }

    return {
        "category": "Unknown",
        "matched_pattern": None,
    }