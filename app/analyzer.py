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
            "no module named",
            "could not find a version that satisfies the requirement",
            "unable to resolve package dependency",
            "is missing from the environment",
        ],
        "Authentication": [
            "authentication failed",
            "unauthorized access",
            "access denied",
            "invalid token",
            "server rejected the supplied credentials",
            "access token has expired",
        ],
        "Network": [
            "connection timed out",
            "connection refused",
            "network unreachable",
            "failed to establish a connection",
            "unable to reach the destination host",
        ],
        "Build": [
            "build failed",
            "compilation failed",
            "compile error",
            "build error",
            "compiler encountered an unexpected token",
            "unable to generate the application package",
        ],
    }

    
    best_match = None
    best_length = 0

    for line in lines:
        line_lower = line.lower()

        for category, keywords in patterns.items():
            for keyword in keywords:
                if keyword in line_lower:
                    length = len(keyword)

                    if length > best_length:
                        best_length = length

                        best_match = {
                            "category": category,
                            "matched_pattern": keyword,
                            "evidence": line,
                        }

    if best_match is not None:
        return best_match

    return {
        "category": "Unknown",
        "matched_pattern": None,
    }  
