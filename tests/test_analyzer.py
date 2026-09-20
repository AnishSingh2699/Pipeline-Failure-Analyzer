from app.main import analyze_log


def test_network_failure():
    log = "ERROR: Connection timed out while connecting to the database."

    result = analyze_log(log)

    assert result["category"] == "Network"


def test_authentication_failure():
    log = "ERROR: Authentication failed. Invalid token."

    result = analyze_log(log)

    assert result["category"] == "Authentication"


def test_unknown_failure():
    log = "Something completely unexpected happened."

    result = analyze_log(log)

    assert result["category"] == "Unknown"