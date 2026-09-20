import sys

def read_log_file(file_path: str) -> str:
    with open(file_path, "r") as file:
        return file.read()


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
        ],
         "Authentication": [
            "authentication failed",
            "unauthorized",
            "access denied",
            "invalid token",
        ],
         "Network": [
            "connection timed out",
            "connection refused",
            "network unreachable",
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

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Please provide a log file path")
        sys.exit(1)

    file_path = sys.argv[1]

    log = read_log_file(file_path)
    result = analyze_log(log)

    print(result)
