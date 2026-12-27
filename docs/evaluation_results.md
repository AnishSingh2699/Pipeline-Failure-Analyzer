# Classifier Evaluation Results

## 1. Evaluation Overview

The Azure DevOps Pipeline Failure Analyzer was evaluated using multiple curated datasets containing pipeline log examples representing five classification categories:

- Dependency
- Authentication
- Network
- Build
- Unknown

The purpose of the evaluation was to assess how effectively the rule-based analyzer identifies pipeline failure categories and to verify that improvements to its classification patterns do not introduce regressions.

The evaluation used four datasets:

Dataset	Examples	Purpose
pipeline_logs.json	54	Main classifier development and evaluation
challenge_logs.json	5	Additional classification challenge examples
unseen_logs.json	10	Additional manually prepared examples
robustness_logs.json	25	Classification behaviour across varied messages
final_validation_logs.json	30	Initial validation and subsequent post-tuning evaluation

The analyzer uses predefined keyword and phrase patterns to classify log messages into the five categories.

## 2. Initial Final Validation Results

The initial evaluation of `final_validation_logs.json` produced the following results:

| Metric | Result |
|---|---:|
| Total examples | 30 |
| Correct predictions | 28 |
| Incorrect predictions | 2 |
| Accuracy | 93.33% |
| Macro precision | 95.00% |
| Macro recall | 93.33% |
| Macro F1-score | 93.14% |

Each category contained six examples.

### 2.1 Category-wise Initial Results

| Category | Precision | Recall | F1-score |
|---|---:|---:|---:|
| Dependency | 100.00% | 66.67% | 80.00% |
| Authentication | 100.00% | 100.00% | 100.00% |
| Network | 100.00% | 100.00% | 100.00% |
| Build | 100.00% | 100.00% | 100.00% |
| Unknown | 75.00% | 100.00% | 85.71% |

## 3. Identified Classification Issues

Two Dependency examples were incorrectly classified as Unknown during the initial evaluation.

**Example 1: Missing Python Module**

Expected category: Dependency

The log contained the phrase:

`module analytics_bridge could not be found`

The analyzer did not recognize this wording because its existing patterns included phrases such as `module not found` and `no module named`.

**Example 2: Unavailable Package Distribution**

Expected category: Dependency

The log contained the phrase:

`No distribution matching version`

The analyzer did not recognize this wording because its existing pattern included `no matching distribution`.

Both cases demonstrated a limitation of literal substring-based pattern matching when equivalent error messages use different word arrangements.

## 4. Classifier Improvements

Two targeted changes were implemented to address the identified issues.

### 4.1 Module Not Found Pattern Recognition

The analyzer's matching logic was extended to recognize module-related messages containing the wording:

`module <module_name> could not be found`

These messages are matched against the existing Dependency pattern `module not found`.

The original log line is retained as evidence, allowing the analyzer to explain which message triggered the classification.

### 4.2 Package Distribution Pattern Recognition

The Dependency pattern list was extended with the additional phrase:

`no distribution matching version`

This allows the analyzer to recognize package distribution errors expressed using this wording.

### 4.3 Regression Checks

A negative test was also added to ensure that an unrelated missing configuration resource is not automatically classified as a Dependency failure.

A Docker COPY failure test was retained and verified to ensure the existing Build classification behaviour remained unaffected.

## 5. Post-Tuning Evaluation Results

After implementing the two improvements, the same final validation dataset was evaluated again.

The analyzer correctly classified all 30 examples.

| Metric | Initial Result | Post-Tuning Result |
|---|---:|---:|
| Total examples | 30 | 30 |
| Correct predictions | 28 | 30 |
| Incorrect predictions | 2 | 0 |
| Accuracy | 93.33% | 100.00% |
| Macro precision | 95.00% | 100.00% |
| Macro recall | 93.33% | 100.00% |
| Macro F1-score | 93.14% | 100.00% |

### 5.1 Post-Tuning Category-wise Results

| Category | Precision | Recall | F1-score |
|---|---:|---:|---:|
| Dependency | 100.00% | 100.00% | 100.00% |
| Authentication | 100.00% | 100.00% | 100.00% |
| Network | 100.00% | 100.00% | 100.00% |
| Build | 100.00% | 100.00% | 100.00% |
| Unknown | 100.00% | 100.00% | 100.00% |

No misclassified examples remained in the post-tuning evaluation.

**Important evaluation note:** The final validation dataset was used to identify the two classification issues and guide the corresponding improvements. Therefore, the post-tuning result is a measure of performance after refinement on that dataset, not an independent holdout evaluation. The original 93.33% result is retained as the pre-tuning baseline.

## 6. Additional Dataset Evaluation

The other three datasets were also evaluated after the classifier improvements.

| Dataset | Total Examples | Correct Predictions | Accuracy |
|---|---:|---:|---:|
| `pipeline_logs.json` | 54 | 54 | 100.00% |
| `unseen_logs.json` | 10 | 10 | 100.00% |
| `robustness_logs.json` | 25 | 25 | 100.00% |

All examples in these datasets were classified correctly.

The results indicate that the two targeted Dependency improvements did not introduce observed classification regressions in these datasets.

## 7. Automated Testing Results

The project test suite was executed after implementing the classifier improvements.

| Test Suite | Tests Passed |
|---|---:|
| Analyzer tests | 86 |
| Complete project test suite | 163 |

All 163 project tests passed.

The automated tests cover the analyzer, Azure DevOps integration, database operations, dataset evaluation, API endpoints and service functionality.

## 8. Limitations

The analyzer uses predefined keyword and phrase patterns rather than semantic language understanding or a machine learning model. Consequently, differently worded expressions of the same underlying error may not always be recognized.

The evaluation datasets are relatively small and curated. Some datasets were used during development and refinement, and the post-tuning final validation result is not an independent measurement of generalization.

The reported accuracy values therefore demonstrate performance on the selected examples and should not be interpreted as a guarantee of equivalent accuracy across all real-world Azure DevOps pipeline logs.

Further evaluation using a larger collection of independently sourced pipeline logs would provide a stronger assessment of the analyzer's generalization capability.

## 9. Conclusion

The Azure DevOps Pipeline Failure Analyzer was evaluated using five curated datasets containing a total of 124 examples across five classification categories. Following targeted improvements to the Dependency classification patterns, all 124 examples were classified correctly in the subsequent evaluations.

The initial evaluation of the final validation dataset produced an accuracy of 93.33%, with two Dependency-related errors classified as Unknown. After implementing two targeted pattern improvements, the same dataset achieved 100.00% accuracy. Since this dataset was used to guide classifier improvements, its post-tuning result is not considered an independent validation measurement.

All 163 automated project tests also passed, covering the analyzer, Azure DevOps integration, database operations, API endpoints, and service functionality.

A supplementary synthetic vocabulary-shift challenge was subsequently conducted using 25 separately prepared examples. The frozen classifier achieved 20.00% accuracy, with all examples in the Dependency, Authentication, Network, and Build categories classified as Unknown. This result highlights the limitations of predefined keyword and phrase matching when unfamiliar terminology is encountered.

The combined findings demonstrate that the analyzer performs consistently on its curated development datasets but has limited recognition capability when presented with substantially different error wording. Its rule-based approach provides explainable classifications and retains Unknown as a fallback when no predefined pattern matches.

Future work could include expanding the classification patterns, investigating semantic-based classification approaches, and evaluating the system using larger collections of independently sourced and anonymized CI/CD pipeline logs.


## 10. Supplementary Synthetic Vocabulary-Shift Challenge Evaluation

### 10.1 Evaluation Purpose

A supplementary evaluation was conducted using a separately prepared synthetic dataset containing 25 pipeline failure log examples. The purpose was to examine how the rule-based classifier behaves when presented with error descriptions that use terminology different from its predefined classification patterns.

The dataset contained five examples for each of the five classification categories:

- Dependency
- Authentication
- Network
- Build
- Unknown

The examples covered scenarios such as unavailable package releases, rejected identity exchanges, interrupted network communication, source-code syntax problems, and deployment governance restrictions.

This dataset was prepared after inspecting the existing classifier patterns. Therefore, it is treated as a synthetic vocabulary-shift challenge dataset rather than a fully blind or externally sourced independent holdout.

### 10.2 Evaluation Results

The frozen classifier was evaluated without modifying its classification rules.

| Metric | Result |
|---|---:|
| Total examples | 25 |
| Correct predictions | 5 |
| Incorrect predictions | 20 |
| Accuracy | 20.00% |
| Macro precision | 4.00% |
| Macro recall | 20.00% |
| Macro F1-score | 6.67% |

### 10.3 Category-wise Results

| Category | Correct | Total | Accuracy |
|---|---:|---:|---:|
| Dependency | 0 | 5 | 0.00% |
| Authentication | 0 | 5 | 0.00% |
| Network | 0 | 5 | 0.00% |
| Build | 0 | 5 | 0.00% |
| Unknown | 5 | 5 | 100.00% |

All 20 examples belonging to the four technical failure categories were classified as Unknown. All five examples intended to represent Unknown failures were correctly classified.

### 10.4 Analysis of Misclassifications

The results demonstrate a limitation of the classifier's predefined keyword and phrase matching approach.

The synthetic examples included alternative descriptions of familiar failure types. For example, package feed responses indicating unavailable releases, rejected OAuth client exchanges, interrupted socket communication, and unterminated source-code strings were not recognized by the existing classification patterns.

Although these descriptions represented Dependency, Authentication, Network, and Build scenarios, the analyzer did not identify matching predefined patterns and consequently returned Unknown.

This behaviour illustrates that the classifier's performance is dependent on the wording of the log messages and the coverage of its predefined patterns.

### 10.5 Discussion

The supplementary evaluation highlights a distinction between classification performance on curated development datasets and performance on examples containing unfamiliar terminology.

While the earlier datasets achieved 100% accuracy, this synthetic challenge evaluation achieved 20.00% accuracy. The result demonstrates that successful classification of previously prepared examples does not guarantee recognition of differently worded failure messages.

The classifier rules were deliberately left unchanged after this evaluation. The results are retained to provide an honest assessment of the current implementation rather than reporting an improved score obtained by tuning against the challenge examples.

### 10.6 Limitations of This Evaluation

The challenge dataset was synthetically prepared after inspecting the existing classifier patterns. It was not collected from independent production environments or external Azure DevOps projects.

Consequently, the results should be interpreted as an exploratory vocabulary-shift evaluation and not as a definitive measurement of real-world generalization.

Further work could investigate broader pattern coverage, semantic classification techniques, and evaluation using independently collected and anonymized CI/CD pipeline logs.

## 11. Fallback Handling and Ambiguous Log Analysis

### 11.1 Overview

The Azure DevOps Pipeline Failure Analyzer incorporates fallback handling at both the Azure DevOps data retrieval stage and the log classification stage. These mechanisms allow the application to handle unavailable pipeline information, communication failures, missing failure logs, and unrecognized error messages without forcing an unsupported classification.

### 11.2 Azure DevOps Retrieval Fallbacks

The `analyze_latest_run()` service function handles several conditions that may occur while retrieving pipeline information.

- If no pipeline runs are available, the application returns a Not Available status.
- If the pipeline completes successfully, the application returns a Succeeded status without performing failure classification.
- If an Azure DevOps request times out, the application returns an explanatory error message.
- If communication with Azure DevOps fails, the application returns an error message indicating a possible connectivity or access-permission issue.
- If a pipeline fails but no failure log can be retrieved, the application reports that the pipeline failed but no failure log was found.

These responses provide controlled handling of retrieval-related problems instead of attempting classification without the required log information.

### 11.3 Classification Fallback

The log analyzer uses predefined keyword and phrase patterns to identify Dependency, Authentication, Network, and Build failures.

When a recognized pattern is found, the analyzer returns the corresponding category, matched pattern, and original log evidence.

If no predefined pattern matches, the analyzer assigns the category Unknown. It also retains the first error-level log line as evidence when such a line is available.

This fallback prevents the application from assigning an unsupported technical category when the available log information does not match its classification rules.

### 11.4 Handling Multiple Errors

The analyzer can identify multiple specific error matches within a failure log.

The first detected specific match is returned as the primary classification, while subsequent matches are included in the `additional_errors` field.

This allows the analysis response to retain multiple detected error messages rather than discarding all but one match.

However, the primary classification is determined by the order in which qualifying matches appear in the log. The application does not establish causal relationships between errors or guarantee that the first detected match represents the actual root cause.

The additional error information is returned in the analysis response, while the current database insertion stores the primary category, matched pattern, and evidence.

### 11.5 Confidence Indicators and Limitations

The current implementation does not calculate numerical confidence scores or probability estimates for its classifications.

Instead, it provides diagnostic information through the assigned category, matched pattern, original log evidence, and any additional detected errors.

The Unknown category acts as a fallback when no predefined classification pattern matches. However, it should not be interpreted as a numerical measure of uncertainty.

Furthermore, the analyzer does not currently distinguish between high-confidence and low-confidence matches or resolve conflicting classifications using semantic analysis.

### 11.6 Future Improvements

Future enhancements could introduce confidence indicators, improved handling of ambiguous messages, and mechanisms for identifying relationships between multiple errors.

Additional improvements could include persistent storage of all detected error matches and evaluation using larger collections of independently sourced CI/CD pipeline logs.

These enhancements could improve diagnostic transparency and provide more comprehensive failure analysis.