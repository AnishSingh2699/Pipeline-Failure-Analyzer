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

| Dataset | Examples | Purpose |
|---|---:|---|
| `pipeline_logs.json` | 54 | Main classifier development and evaluation dataset |
| `unseen_logs.json` | 10 | Additional manually prepared test examples |
| `robustness_logs.json` | 25 | Testing classification behaviour across varied log messages |
| `final_validation_logs.json` | 30 | Initial validation and subsequent post-tuning evaluation |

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

The initial evaluation of the final validation dataset produced an accuracy of 93.33%, with two Dependency-related errors classified as Unknown.

Two targeted improvements were implemented to recognize additional module-not-found and package-distribution error patterns. Following these changes, the analyzer correctly classified all 30 examples in the same dataset, producing a post-tuning accuracy of 100.00%.

The additional dataset evaluations also produced 100.00% accuracy, and all 163 automated project tests passed.

These results demonstrate that targeted improvements to the rule-based classifier can address identified wording variations while maintaining the tested classification behaviour.

Future work could include evaluating a larger independently collected dataset and exploring semantic-based classification to improve the recognition of differently worded pipeline failures.