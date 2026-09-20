from app.main import analyze_log


def test_network_failure():
    log = """Starting pipeline...
Installing dependencies...
Running build...
Connecting to database...
ERROR: Connection timed out while connecting to the database.
Cleaning up...
Pipeline finished."""

    result = analyze_log(log)

    assert result["category"] == "Network"
    assert result["evidence"] == "ERROR: Connection timed out while connecting to the database."


def test_authentication_failure():
    log = "ERROR: Authentication failed. Invalid token."

    result = analyze_log(log)

    assert result["category"] == "Authentication"


def test_unknown_failure():
    log = "Something completely unexpected happened."

    result = analyze_log(log)

    assert result["category"] == "Unknown"

def test_first_matching_failure():
    log = """Starting pipeline...
Installing dependencies...
Running build...
ERROR: Connection timed out while connecting to the database.
ERROR: Authentication failed. Invalid token.
Cleaning up...
Pipeline finished."""

    result = analyze_log(log)

    assert result["category"] == "Network"
    assert result["evidence"] == "ERROR: Connection timed out while connecting to the database."