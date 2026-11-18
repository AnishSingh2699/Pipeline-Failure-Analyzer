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
            "unable to resolve dependency tree",
            "no matching version found",
            "could not locate the requested wheel",
            "no artifact matching",
            "required library from the configured artifact repository",
        ],
        "Authentication": [
            "authentication failed",
            "unauthorized access",
            "unauthorized: authentication required",
            "access denied",
            "invalid token",
            "server rejected the supplied credentials",
            "access token has expired",
            "denied: requested access to the resource is denied",
            "401 unauthorized",
            "service principal was rejected",
            "identity provider refused to issue an access token",
            "federated identity assertion was not accepted",
        ],
        "Network": [
            "connection timed out",
            "connection refused",
            "network unreachable",
            "failed to establish a connection",
            "unable to reach the destination host",
            "no such host",
            "cannot connect to the docker daemon",
            "econnrefused",
            "could not establish a route",
            "closed the tcp session before returning",
            "returned servfail",
        ],
        "Build": [
            "build failed",
            "compilation failed",
            "compile error",
            "build error",
            "compiler encountered an unexpected token",
            "unable to generate the application package",
            "copy failed: file not found in build context",
            "unknown instruction:",
            "missing script:",
            "error ts",
            "compiler stopped while parsing",
            "linker could not resolve external symbols",
            "resource generation task terminated with exit code",
        ],
    }

    generic_summaries = [
        "build failed",
        "compilation failed",
    ]

    best_match = None
    best_priority = (-1, -1, -1, -1)
    unknown_evidence = None
    specific_matches = []

    for line_number, line in enumerate(lines):
        line_lower = line.lower().strip()

        if line_lower.startswith(("info:", "warning:")):
            if "error:" in line_lower or "fatal:" in line_lower:
                severity = 2
            else:
                severity = 0
        elif any(
            marker in line_lower
            for marker in ("error:", "##[error]", "fatal:", "##[fatal]")
        ):
            severity = 2
        elif any(marker in line_lower for marker in ("##[warning]", "##[section]")):
            severity = 0
        else:
            severity = 1

        if severity == 2:
            unknown_evidence = line

        if severity == 0:
            continue

        for category, keywords in patterns.items():
            for keyword in keywords:
                if keyword in line_lower:
                    diagnostic_score = 0 if keyword in generic_summaries else 1

                    if diagnostic_score == 1 and severity == 2:
                        existing_match = next(
                            (
                                match for match in specific_matches
                                if match["evidence"] == line
                            ),
                            None,
                        )

                        if existing_match is None:
                            specific_matches.append({
                                "category": category,
                                "matched_pattern": keyword,
                                "evidence": line,
                            })

                    priority = (
                        severity,
                        diagnostic_score,
                        line_number,
                        len(keyword),
                    )

                    if priority > best_priority:
                        best_priority = priority

                        best_match = {
                            "category": category,
                            "matched_pattern": keyword,
                            "evidence": line,
                        }

    if specific_matches:
        primary_match = specific_matches[0]
        additional_errors = specific_matches[1:]

        return {
            **primary_match,
            "additional_errors": additional_errors,
        }

    if best_match is not None:
        return {
            **best_match,
            "additional_errors": [],
        }

    return {
        "category": "Unknown",
        "matched_pattern": None,
        "evidence": unknown_evidence,
    }


