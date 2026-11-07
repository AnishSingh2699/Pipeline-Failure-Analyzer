from app.analyzer import analyze_log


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

def test_most_specific_matching_failure():
    log = """Starting pipeline...
Installing dependencies...
Running build...
ERROR: Connection timed out while connecting to the database.
ERROR: Authentication failed. Invalid token.
Cleaning up...
Pipeline finished."""

    result = analyze_log(log)

    assert result["category"] == "Authentication"
    assert result["evidence"] == "ERROR: Authentication failed. Invalid token."

def test_dependency_command_is_not_failure():
    log = "INFO: Running pip install requests"

    result = analyze_log(log)

    assert result["category"] == "Unknown"

def test_dns_configuration_is_not_failure():
    log = "INFO: Configuring DNS settings"

    result = analyze_log(log)

    assert result["category"] == "Unknown"

def test_http_status_code_without_context_is_not_failure():
    log = "INFO: Retry policy configured for status code 401"

    result = analyze_log(log)

    assert result["category"] == "Unknown"


def test_missing_python_module():
    log = "ModuleNotFoundError: No module named 'requests'"

    result = analyze_log(log)

    assert result["category"] == "Dependency"
    assert result["matched_pattern"] == "no module named"
    assert result["evidence"] == log

def test_no_matching_package_version():
    log = "ERROR: Could not find a version that satisfies the requirement example-package==99.99"

    result = analyze_log(log)

    assert result["category"] == "Dependency"
    assert result["matched_pattern"] == "could not find a version that satisfies the requirement"

def test_compilation_failure():
    log = "ERROR: Compilation failed"

    result = analyze_log(log)

    assert result["category"] == "Build"
    assert result["matched_pattern"] == "compilation failed"
    assert result["evidence"] == log

def test_later_error_takes_priority_over_longer_earlier_match():
    log = """ERROR: Unable to generate the application package.
ERROR: Invalid token. Authentication failed."""

    result = analyze_log(log)

    assert result["category"] == "Authentication"
    assert result["evidence"] == "ERROR: Invalid token. Authentication failed."

def test_error_takes_priority_over_warning():
    log = """ERROR: Compilation failed.
WARNING: Authentication failed during an optional check."""

    result = analyze_log(log)

    assert result["category"] == "Build"
    assert result["evidence"] == "ERROR: Compilation failed."

def test_later_failure_takes_priority_over_earlier_documentation():
    log = """Deployment documentation: Authentication failed errors may occur.
Connection timed out while contacting the deployment server."""

    result = analyze_log(log)

    assert result["category"] == "Network"
    assert result["evidence"] == "Connection timed out while contacting the deployment server."

def test_azure_devops_error_takes_priority_over_warning():
    log = """##[error]Compilation failed.
##[warning]Authentication failed during an optional check."""

    result = analyze_log(log)

    assert result["category"] == "Build"
    assert result["evidence"] == "##[error]Compilation failed."

def test_azure_devops_error_marker_with_leading_text():
    log = """Task output: ##[error]Compilation failed.
Authentication failed during deployment."""

    result = analyze_log(log)

    assert result["category"] == "Build"
    assert result["evidence"] == "Task output: ##[error]Compilation failed."

def test_error_marker_mentioned_in_documentation():
    log = """INFO: Documentation example: ##[error]Compilation failed.
Actual failure: Connection timed out while contacting the server."""

    result = analyze_log(log)

    assert result["category"] == "Network"
    assert result["evidence"] == "Actual failure: Connection timed out while contacting the server."

def test_fatal_marker_mentioned_in_warning():
    log = """WARNING: Documentation example: ##[fatal]Build failed.
Actual failure: Authentication failed while accessing the deployment service."""

    result = analyze_log(log)

    assert result["category"] == "Authentication"
    assert result["evidence"] == "Actual failure: Authentication failed while accessing the deployment service."

def test_fatal_error_takes_priority_over_normal_failure():
    log = """Connection timed out while contacting the server.
Task output: ##[fatal]Compilation failed."""

    result = analyze_log(log)

    assert result["category"] == "Build"
    assert result["evidence"] == "Task output: ##[fatal]Compilation failed."

def test_error_prefix_takes_priority_over_warning_marker():
    log = """WARNING: ERROR: Compilation failed.
Connection timed out while contacting the server."""

    result = analyze_log(log)

    assert result["category"] == "Build"
    assert result["evidence"] == "WARNING: ERROR: Compilation failed."