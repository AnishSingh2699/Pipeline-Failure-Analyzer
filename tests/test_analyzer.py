import pytest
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
    assert (
        result["evidence"]
        == "ERROR: Connection timed out while connecting to the database."
    )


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

    assert result["category"] == "Network"
    assert (
        result["evidence"]
        == "ERROR: Connection timed out while connecting to the database."
    )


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
    assert (
        result["matched_pattern"]
        == "could not find a version that satisfies the requirement"
    )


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

    assert result["category"] == "Build"
    assert result["evidence"] == "ERROR: Unable to generate the application package."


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
    assert (
        result["evidence"]
        == "Connection timed out while contacting the deployment server."
    )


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
    assert (
        result["evidence"]
        == "Actual failure: Connection timed out while contacting the server."
    )


def test_fatal_marker_mentioned_in_warning():
    log = """WARNING: Documentation example: ##[fatal]Build failed.
Actual failure: Authentication failed while accessing the deployment service."""

    result = analyze_log(log)

    assert result["category"] == "Authentication"
    assert (
        result["evidence"]
        == "Actual failure: Authentication failed while accessing the deployment service."
    )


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


def test_docker_copy_missing_file_is_build_failure():
    log = """Starting Docker image build...
Step 1/5 : FROM python:3.13
Step 2/5 : WORKDIR /app
Step 3/5 : COPY requirements.txt .
Step 4/5 : COPY package.json .
COPY failed: file not found in build context
The Docker build process exited with code 1.
Pipeline task failed."""

    result = analyze_log(log)

    assert result["category"] == "Build"
    assert result["matched_pattern"] == "copy failed: file not found in build context"
    assert result["evidence"] == "COPY failed: file not found in build context"


def test_docker_registry_authentication_failure():
    log = """Starting Docker image build...
Pulling base image from registry...
Authenticating with container registry...
unauthorized: authentication required
Failed to pull image.
Docker build process exited with code 1."""

    result = analyze_log(log)

    assert result["category"] == "Authentication"
    assert result["matched_pattern"] == "unauthorized: authentication required"
    assert result["evidence"] == "unauthorized: authentication required"


def test_docker_registry_dns_resolution_failure():
    log = """Starting Docker image build...
Pulling base image from registry...
Resolving registry address...
lookup registry-1.docker.io: no such host
Failed to pull base image.
Docker build process exited with code 1."""

    result = analyze_log(log)

    assert result["category"] == "Network"
    assert result["matched_pattern"] == "no such host"
    assert result["evidence"] == "lookup registry-1.docker.io: no such host"


def test_docker_daemon_unavailable_is_network_failure():
    log = """Starting Docker build...
Connecting to Docker daemon...
Cannot connect to the Docker daemon at unix:///var/run/docker.sock. Is the docker daemon running?
Docker build process exited with code 1."""

    result = analyze_log(log)

    assert result["category"] == "Network"
    assert result["matched_pattern"] == "cannot connect to the docker daemon"
    assert (
        result["evidence"]
        == "Cannot connect to the Docker daemon at unix:///var/run/docker.sock. Is the docker daemon running?"
    )


def test_docker_image_push_permission_denied():
    log = """Building Docker image...
Successfully built image.
Pushing image to container registry...
denied: requested access to the resource is denied
Docker push failed."""

    result = analyze_log(log)

    assert result["category"] == "Authentication"
    assert (
        result["matched_pattern"]
        == "denied: requested access to the resource is denied"
    )
    assert result["evidence"] == "denied: requested access to the resource is denied"


def test_docker_build_missing_python_dependency():
    log = """Starting Docker image build...
Step 4/6 : RUN pip install -r requirements.txt
ERROR: Could not find a version that satisfies the requirement nonexistent-package-xyz
ERROR: No matching distribution found
The Docker build process exited with code 1."""

    result = analyze_log(log)

    assert result["category"] == "Dependency"
    assert (
        result["matched_pattern"]
        == "could not find a version that satisfies the requirement"
    )
    assert (
        result["evidence"]
        == "ERROR: Could not find a version that satisfies the requirement nonexistent-package-xyz"
    )


def test_dockerfile_invalid_instruction_is_build_failure():
    log = """Starting Docker image build...
Step 1/4 : FROM python:3.13
Step 2/4 : WORKDIR /app
Step 3/4 : COPY requirements.txt .
ERROR: Dockerfile parse error: unknown instruction: RUNN
Docker build process exited with code 1."""

    result = analyze_log(log)

    assert result["category"] == "Build"
    assert result["matched_pattern"] == "unknown instruction:"
    assert (
        result["evidence"] == "ERROR: Dockerfile parse error: unknown instruction: RUNN"
    )


def test_npm_dependency_tree_resolution_failure():
    log = """Starting npm installation...
npm install
npm ERR! code ERESOLVE
npm ERR! ERESOLVE unable to resolve dependency tree
npm ERR! Found: react@18.2.0
npm ERR! peer react@"^17.0.0" from some-package@2.0.0
npm ERR! Fix the upstream dependency conflict."""

    result = analyze_log(log)

    assert result["category"] == "Dependency"
    assert result["matched_pattern"] == "unable to resolve dependency tree"
    assert result["evidence"] == "npm ERR! ERESOLVE unable to resolve dependency tree"


def test_npm_missing_build_script():
    log = """Starting frontend build...
npm run build
npm ERR! Missing script: "build"
npm ERR! To see a list of scripts, run:
npm ERR!   npm run"""

    result = analyze_log(log)

    assert result["category"] == "Build"
    assert result["matched_pattern"] == "missing script:"
    assert result["evidence"] == 'npm ERR! Missing script: "build"'


def test_npm_registry_authentication_failure():
    log = """Installing private packages...
npm ERR! code E401
npm ERR! 401 Unauthorized - GET https://registry.npmjs.org/private-package"""

    result = analyze_log(log)

    assert result["category"] == "Authentication"
    assert result["matched_pattern"] == "401 unauthorized"
    assert (
        result["evidence"]
        == "npm ERR! 401 Unauthorized - GET https://registry.npmjs.org/private-package"
    )


def test_npm_registry_connection_refused():
    log = """Installing dependencies...
npm ERR! code ECONNREFUSED
npm ERR! FetchError: request failed, reason: connect ECONNREFUSED 104.16.0.0:443"""

    result = analyze_log(log)

    assert result["category"] == "Network"
    assert result["matched_pattern"] == "econnrefused"
    assert (
        result["evidence"]
        == "npm ERR! FetchError: request failed, reason: connect ECONNREFUSED 104.16.0.0:443"
    )


def test_npm_package_version_unavailable():
    log = """Installing dependencies...
npm ERR! code ETARGET
npm ERR! notarget No matching version found for package-x@9.9.9."""

    result = analyze_log(log)

    assert result["category"] == "Dependency"
    assert result["matched_pattern"] == "no matching version found"
    assert (
        result["evidence"]
        == "npm ERR! notarget No matching version found for package-x@9.9.9."
    )


def test_typescript_compilation_failure():
    log = """Starting TypeScript compilation...
src/index.ts(5,7): error TS2322: Type 'string' is not assignable to type 'number'.
Compilation failed."""

    result = analyze_log(log)

    assert result["category"] == "Build"
    assert result["matched_pattern"] == "error ts"
    assert (
        result["evidence"]
        == "src/index.ts(5,7): error TS2322: Type 'string' is not assignable to type 'number'."
    )


def test_npm_dependency_diagnostic_beats_generic_build_summary():
    log = """npm ERR! ERESOLVE unable to resolve dependency tree
Build failed."""

    result = analyze_log(log)

    assert result["category"] == "Dependency"
    assert result["matched_pattern"] == "unable to resolve dependency tree"
    assert result["evidence"] == "npm ERR! ERESOLVE unable to resolve dependency tree"


def test_recovered_and_irrelevant_errors_are_not_classified_as_failures():
    logs = [
        # Build
        "INFO: Previous build failed on first attempt, but retry completed successfully.",
        "INFO: Compilation failed in an optional module, but the main build succeeded.",
        "INFO: Build failed in the previous run. Current build completed successfully.",
        # Dependency
        "INFO: No matching distribution found for an optional package. Optional feature disabled.",
        "WARNING: No module found for an unused component.",
        # Authentication
        "INFO: Authentication failed on first attempt, but refreshed credentials worked.",
        "INFO: Previous deployment used an expired access token. New token authenticated successfully.",
        # Network
        "INFO: Connection refused by the old endpoint. Deployment succeeded through the backup endpoint.",
        "WARNING: Network unreachable for an optional service. Continuing without it.",
        "INFO: Previous connection timed out, but the retry connected successfully.",
        # Unknown / general
        "INFO: All pipeline stages completed successfully.",
        "WARNING: An optional task was skipped. Pipeline completed successfully.",
    ]

    for log in logs:
        result = analyze_log(log)

        assert result["category"] == "Unknown", f"Unexpected classification for: {log}"
        assert result["matched_pattern"] is None, f"Unexpected pattern for: {log}"


def test_genuine_authentication_error_followed_by_recovery():
    log = """INFO: Starting deployment.
ERROR: Authentication failed. Invalid token.
INFO: Credentials refreshed successfully.
INFO: Deployment completed."""

    result = analyze_log(log)

    assert result["category"] == "Authentication"
    assert result["matched_pattern"] == "authentication failed"
    assert result["evidence"] == "ERROR: Authentication failed. Invalid token."


def test_genuine_network_error_surrounded_by_info_messages():
    log = """INFO: Starting deployment.
INFO: Checking remote endpoint.
ERROR: Connection timed out while contacting deployment server.
INFO: Retrying connection.
INFO: Deployment checks completed."""

    result = analyze_log(log)

    assert result["category"] == "Network"
    assert result["matched_pattern"] == "connection timed out"
    assert (
        result["evidence"]
        == "ERROR: Connection timed out while contacting deployment server."
    )


def test_multiple_failure_categories_select_latest_error():
    log = """ERROR: No matching distribution found for package-x.
ERROR: Connection timed out while contacting package registry."""

    result = analyze_log(log)

    assert result["category"] == "Dependency"
    assert result["matched_pattern"] == "no matching distribution"
    assert result["evidence"] == "ERROR: No matching distribution found for package-x."


def test_genuine_error_takes_priority_over_warning():
    log = """WARNING: No module found for an optional component.
ERROR: Access denied while deploying application."""

    result = analyze_log(log)

    assert result["category"] == "Authentication"
    assert result["matched_pattern"] == "access denied"
    assert result["evidence"] == "ERROR: Access denied while deploying application."


def test_genuine_build_failure_remains_evidence_after_successful_retry():
    log = """ERROR: Compilation failed.
INFO: Retrying build.
INFO: Build completed successfully."""

    result = analyze_log(log)

    assert result["category"] == "Build"
    assert result["matched_pattern"] == "compilation failed"
    assert result["evidence"] == "ERROR: Compilation failed."


def test_unknown_failure_preserves_error_evidence():
    log = """Starting pipeline...
ERROR: Failed to initialize the deployment environment.
Cleaning up...
Pipeline finished."""

    result = analyze_log(log)

    assert result["category"] == "Unknown"
    assert result["matched_pattern"] is None
    assert (
        result["evidence"] == "ERROR: Failed to initialize the deployment environment."
    )


def test_dependency_artifact_resolver_failure():
    log = (
        "ERROR: Artifact resolver could not locate "
        "the requested wheel in any configured index."
    )

    result = analyze_log(log)

    assert result["category"] == "Dependency"
    assert result["matched_pattern"] == "could not locate the requested wheel"


def test_authentication_service_principal_rejected():
    log = "ERROR: The service principal was rejected " "during token exchange."

    result = analyze_log(log)

    assert result["category"] == "Authentication"
    assert result["matched_pattern"] == "service principal was rejected"


def test_network_route_to_registry_failure():
    log = "ERROR: The agent could not establish a route " "to the package registry."

    result = analyze_log(log)

    assert result["category"] == "Network"
    assert result["matched_pattern"] == "could not establish a route"


def test_build_compiler_unexpected_symbol():
    log = (
        "ERROR: The compiler stopped while parsing "
        "an unexpected symbol in Program.cs."
    )

    result = analyze_log(log)

    assert result["category"] == "Build"
    assert result["matched_pattern"] == "compiler stopped while parsing"


def test_dependency_package_feed_missing_artifact():
    log = (
        "ERROR: Package feed returned no artifact "
        "matching the requested library version."
    )

    result = analyze_log(log)

    assert result["category"] == "Dependency"


def test_dependency_artifact_repository_unavailable():
    log = (
        "ERROR: Unable to retrieve the required library "
        "from the configured artifact repository."
    )

    result = analyze_log(log)

    assert result["category"] == "Dependency"


def test_authentication_identity_provider_refuses_token():
    log = (
        "ERROR: Identity provider refused to issue an access token "
        "for the pipeline application."
    )

    result = analyze_log(log)

    assert result["category"] == "Authentication"


def test_authentication_federated_identity_assertion_rejected():
    log = (
        "ERROR: Federated identity assertion was not accepted "
        "by the configured identity provider."
    )

    result = analyze_log(log)

    assert result["category"] == "Authentication"


def test_network_remote_registry_closes_tcp_session():
    log = (
        "ERROR: Remote registry closed the TCP session "
        "before returning the requested data."
    )

    result = analyze_log(log)

    assert result["category"] == "Network"


def test_network_dns_lookup_servfail():
    log = "ERROR: DNS lookup for registry.internal returned SERVFAIL."

    result = analyze_log(log)

    assert result["category"] == "Network"


def test_build_linker_unresolved_external_symbols():
    log = (
        "ERROR: Linker could not resolve external symbols "
        "while generating the application executable."
    )

    result = analyze_log(log)

    assert result["category"] == "Build"


def test_build_resource_generation_task_failure():
    log = "ERROR: Resource generation task terminated " "with exit code 7."

    result = analyze_log(log)

    assert result["category"] == "Build"


def test_successful_dns_lookup_does_not_cause_network_classification():
    log = (
        "ERROR: DNS lookup completed successfully, but the application "
        "failed to parse its deployment manifest."
    )

    result = analyze_log(log)

    assert result["category"] == "Unknown"


def test_successful_tcp_session_close_does_not_cause_network_classification():
    log = (
        "ERROR: Remote registry closed the TCP session normally "
        "after the artifact was downloaded, but the deployment "
        "manifest could not be parsed."
    )

    result = analyze_log(log)

    assert result["category"] == "Unknown"


def test_successful_resource_generation_does_not_cause_build_classification():
    log = (
        "ERROR: Resource generation task terminated after completing "
        "successfully, but the deployment manifest could not be parsed."
    )

    result = analyze_log(log)

    assert result["category"] == "Unknown"


def test_authentication_phrase_in_info_line_does_not_override_actual_error():
    log = (
        "INFO: Example authentication message: "
        "Identity provider refused to issue an access token.\n"
        "ERROR: Deployment manifest validation failed due to invalid syntax."
    )

    result = analyze_log(log)

    assert result["category"] == "Unknown"


def test_linker_phrase_in_info_line_does_not_override_actual_error():
    log = (
        "INFO: Previous build reported: "
        "Linker could not resolve external symbols.\n"
        "ERROR: Deployment manifest validation failed due to invalid syntax."
    )

    result = analyze_log(log)

    assert result["category"] == "Unknown"


def test_dependency_phrase_in_info_line_does_not_override_actual_error():
    log = (
        "INFO: Previous deployment reported no artifact matching "
        "the requested version.\n"
        "ERROR: Deployment manifest validation failed due to invalid syntax."
    )

    result = analyze_log(log)

    assert result["category"] == "Unknown"


def test_federated_identity_phrase_in_info_line_does_not_override_actual_error():
    log = (
        "INFO: Previous deployment reported that the federated identity "
        "assertion was not accepted.\n"
        "ERROR: Deployment manifest validation failed due to invalid syntax."
    )

    result = analyze_log(log)

    assert result["category"] == "Unknown"


def test_multiple_errors_prioritizes_earliest_failure():
    log = (
        "INFO: Starting deployment.\n"
        "WARNING: Package cache is unavailable.\n"
        "ERROR: Authentication failed while accessing the artifact feed.\n"
        "ERROR: Unable to retrieve the required dependency.\n"
        "ERROR: Build failed.\n"
    )

    result = analyze_log(log)

    assert result["category"] == "Authentication"


def test_specific_failure_takes_priority_over_earlier_build_summary():
    log = (
        "INFO: Starting deployment.\n"
        "ERROR: Build failed.\n"
        "ERROR: Authentication failed while accessing the artifact feed.\n"
    )

    result = analyze_log(log)

    assert result["category"] == "Authentication"


def test_later_root_cause_takes_priority_over_earlier_errors():
    log = (
        "INFO: Starting deployment.\n"
        "ERROR: Unable to retrieve the required dependency.\n"
        "ERROR: Build failed.\n"
        "ERROR: Authentication failed while accessing the artifact feed.\n"
    )

    result = analyze_log(log)

    assert result["category"] == "Authentication"


def test_multiple_specific_errors_follow_existing_priority():
    log = (
        "INFO: Starting deployment.\n"
        "ERROR: Authentication failed while accessing the artifact feed.\n"
        "ERROR: Network connection timed out while contacting the registry.\n"
    )

    result = analyze_log(log)

    assert result["category"] == "Authentication"


def test_multiple_errors_returns_specific_additional_errors_only():
    log = (
        "INFO: Starting deployment.\n"
        "ERROR: Authentication failed while accessing the artifact feed.\n"
        "ERROR: Unable to retrieve the required library "
        "from the configured artifact repository.\n"
        "ERROR: Build failed.\n"
    )

    result = analyze_log(log)

    assert result["category"] == "Authentication"
    assert len(result["additional_errors"]) == 1

    assert result["additional_errors"][0]["category"] == "Dependency"


def test_multiple_patterns_on_same_line_create_only_one_match():
    log = (
        "INFO: Starting deployment.\n"
        "ERROR: Could not find a version that satisfies the requirement "
        "requests; no matching distribution found.\n"
        "ERROR: Authentication failed while accessing the artifact feed.\n"
    )

    result = analyze_log(log)

    assert result["category"] == "Dependency"
    assert len(result["additional_errors"]) == 1
    assert result["additional_errors"][0]["category"] == "Authentication"


def test_multiple_patterns_on_same_line_create_only_one_match():
    log = (
        "INFO: Starting deployment.\n"
        "ERROR: Could not find a version that satisfies the requirement "
        "requests; no matching distribution found.\n"
        "ERROR: Authentication failed while accessing the artifact feed.\n"
    )

    result = analyze_log(log)

    assert result["category"] == "Dependency"
    assert len(result["additional_errors"]) == 1
    assert result["additional_errors"][0]["category"] == "Authentication"


def test_dependency_package_absent_from_configured_sources():
    log = (
        "ERROR: Package resolution failed because telemetry-core "
        "was absent from all configured sources."
    )

    result = analyze_log(log)

    assert result["category"] == "Dependency"


def test_dependency_container_image_not_found_in_registry():
    log = (
        "ERROR: Container image build-agent:latest could not be pulled "
        "because the registry does not contain the requested image."
    )

    result = analyze_log(log)

    assert result["category"] == "Dependency"


@pytest.mark.parametrize(
    "case_id, expected_category, log",
    [
        (
            2,
            "Authentication",
            "ERROR: The deployment agent credentials were rejected by the target service.",
        ),
        (
            3,
            "Network",
            "ERROR: The remote endpoint stopped responding before the configuration request completed.",
        ),
        (
            4,
            "Build",
            "ERROR: Compiler encountered an invalid expression in deployment_config.cs at line 42.",
        ),
        (
            5,
            "Unknown",
            "ERROR: Deployment coordinator rejected the transition because the release state vector was inconsistent with its execution ledger.",
        ),
        (
            7,
            "Authentication",
            "ERROR: Service account is not authorized to perform the requested deployment operation.",
        ),
        (
            8,
            "Network",
            "ERROR: Connection attempt exceeded the configured waiting period without receiving a response.",
        ),
        (
            9,
            "Build",
            "ERROR: Project configuration parser encountered an unexpected token in the build definition.",
        ),
        (
            10,
            "Unknown",
            "ERROR: Artifact manifest reconciliation failed because its provenance graph contained an unsupported relationship.",
        ),
        (
            11,
            "Dependency",
            "ERROR: Package archive could not be located in the configured mirror.\n"
            "ERROR: Authentication failed while contacting the package service.",
        ),
        (
            12,
            "Authentication",
            "ERROR: Deployment credentials were refused by the identity service.\n"
            "ERROR: Remote host terminated the communication session.",
        ),
        (
            13,
            "Network",
            "ERROR: Remote server closed the connection during artifact transfer.\n"
            "ERROR: Compiler failed to generate the application binary.",
        ),
        (
            14,
            "Build",
            "ERROR: Compilation stopped because the source contained an invalid declaration.\n"
            "ERROR: Required package could not be retrieved from the configured source.",
        ),
        (
            15,
            "Unknown",
            "INFO: Previous attempt could not find a version matching the requested package.\n"
            "ERROR: Deployment scheduler rejected the execution plan because its dependency graph contained a circular state reference.",
        ),
        (
            16,
            "Dependency",
            "ERROR: Package archive checksum verification failed and the downloaded library cannot be installed.",
        ),
        (
            17,
            "Authentication",
            "ERROR: Deployment session rejected because the supplied credentials are no longer valid.",
        ),
        (
            18,
            "Network",
            "ERROR: No valid network route exists to reach the internal deployment endpoint.",
        ),
        (
            19,
            "Build",
            "ERROR: Source file parsing stopped after an unexpected end-of-file token was encountered.",
        ),
        (
            20,
            "Unknown",
            "ERROR: Execution coordinator detected an invalid transition between two internally consistent workflow snapshots.",
        ),
        (
            21,
            "Dependency",
            "ERROR: Dependency resolution stopped because component data-engine requires a release that is not published in the package catalogue.",
        ),
        (
            22,
            "Authentication",
            "ERROR: Identity validation completed, but the principal does not hold the role required to modify the deployment environment.",
        ),
        (
            23,
            "Network",
            "ERROR: The internal service refused the incoming connection on the configured endpoint.",
        ),
        (
            24,
            "Build",
            "ERROR: Code generation completed without producing the source file required by the compilation stage.",
        ),
        (
            25,
            "Unknown",
            "ERROR: Workflow scheduler detected a conflict between execution epochs and rejected the pending orchestration request.",
        ),
    ],
)
def test_robustness_dataset_examples(case_id, expected_category, log):
    result = analyze_log(log)

    assert result["category"] == expected_category, (
        f"Robustness example {case_id} was classified as "
        f"{result['category']} instead of {expected_category}"
    )


@pytest.mark.parametrize(
    "log, expected_primary, expected_additional",
    [
        (
            "ERROR: Package archive could not be located in the configured mirror.\n"
            "ERROR: Authentication failed while contacting the package service.",
            "Dependency",
            ["Authentication"],
        ),
        (
            "ERROR: Deployment credentials were refused by the identity service.\n"
            "ERROR: Remote host terminated the communication session.",
            "Authentication",
            ["Network"],
        ),
        (
            "ERROR: Remote server closed the connection during artifact transfer.\n"
            "ERROR: Compiler failed to generate the application binary.",
            "Network",
            ["Build"],
        ),
        (
            "ERROR: Compilation stopped because the source contained an invalid declaration.\n"
            "ERROR: Required package could not be retrieved from the configured source.",
            "Build",
            ["Dependency"],
        ),
    ],
)
def test_robustness_multiple_errors(log, expected_primary, expected_additional):
    result = analyze_log(log)

    assert result["category"] == expected_primary
    assert [
        error["category"] for error in result["additional_errors"]
    ] == expected_additional
