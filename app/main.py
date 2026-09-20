def analyze_log(log: str) -> dict:
    """
    Analyze a pipeline log and identify a likely failure category.
    """

    lines = log.splitlines()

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

    for line in lines:
        line_lower = line.lower()

        for category, keywords in patterns.items():
            for keyword in keywords:
                if keyword in line_lower:
                    return {
                        "category": category,
                        "matched_pattern": keyword,
                        "evidence": line,
                    }

    return {
        "category": "Unknown",
        "matched_pattern": None,
    }