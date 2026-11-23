# Classifier Evaluation Results

## 1. Evaluation Overview

The Azure DevOps Pipeline Failure Analyzer was evaluated using a curated validation dataset containing 30 pipeline log examples.

The dataset contains six examples for each of the five classification categories:

- Dependency
- Authentication
- Network
- Build
- Unknown

The purpose of this evaluation was to assess how effectively the rule-based analyzer identifies pipeline failure categories when presented with log messages not used in the main development dataset.

## 2. Overall Results

| Metric | Result |
|---|---:|
| Total examples | 30 |
| Correct predictions | 28 |
| Incorrect predictions | 2 |
| Accuracy | 93.33% |
| Macro precision | 95.00% |
| Macro recall | 93.33% |
| Macro F1-score | 93.14% |

## 3. Category-wise Results

| Category | Precision | Recall | F1-score |
|---|---:|---:|---:|
| Dependency | 100.00% | 66.67% | 80.00% |
| Authentication | 100.00% | 100.00% | 100.00% |
| Network | 100.00% | 100.00% | 100.00% |
| Build | 100.00% | 100.00% | 100.00% |
| Unknown | 75.00% | 100.00% | 85.71% |

## 4. Misclassified Examples

Two Dependency examples were incorrectly classified as Unknown.

**Example 1**

Expected category: Dependency

The log contained the phrase:

`module analytics_bridge could not be found`

The analyzer did not recognize this wording because its existing patterns use phrases such as `module not found` and `no module named`.

**Example 2**

Expected category: Dependency

The log contained the phrase:

`No distribution matching version`

The analyzer did not recognize this wording because its existing pattern uses `no matching distribution`.

Both cases demonstrate a limitation of exact substring-based pattern matching.

## 5. Observations

- Authentication, Network, Build and Unknown achieved 100% recall on this dataset.
- Dependency achieved 66.67% recall because two examples used wording not covered by the existing rules.
- Dependency precision remained at 100%, meaning every prediction classified as Dependency was correct.
- The two missed Dependency examples were classified as Unknown rather than incorrectly assigned to another known category.

## 6. Limitations

The analyzer uses predefined keyword and phrase patterns rather than semantic language understanding. Consequently, different expressions of the same underlying error may not always be recognized.

The validation dataset is relatively small and curated. These results demonstrate performance on the selected examples, but they should not be interpreted as a guarantee of equivalent accuracy on all real-world Azure DevOps pipeline logs.

## 7. Conclusion

The analyzer correctly classified 28 out of 30 validation examples, achieving an accuracy of 93.33%.

The results demonstrate that the current rule-based approach can identify several common pipeline failure categories. Dependency-related wording variations remain an area for improvement.

Future work could explore broader pattern coverage or semantic-based classification to improve recognition of differently worded errors.