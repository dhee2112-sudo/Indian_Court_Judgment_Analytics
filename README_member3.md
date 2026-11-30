
# Member 3: Statistical Analysis and Machine Learning

## Project
A Statistical and Machine Learning Study of Judicial Disposal Patterns in the Telangana High Court (2021–2025)

## Overview
This component investigates registration-to-decision intervals in cases recorded by the Telangana High Court between 2021 and 2025. It examines interval distributions, comparisons across case types, statistical testing, regression analysis and classification performance.

## Research Objectives
- Examine registration-to-decision interval distributions.
- Compare intervals across case types.
- Conduct statistical tests to investigate differences between groups.
- Develop and evaluate regression models.
- Compare classification models against a baseline.
- Interpret results while acknowledging limitations.

## Dataset
The analysis uses the Telangana High Court dataset covering 2021–2025.

Registration-to-decision intervals are calculated using registration dates and decision dates. Records with invalid dates, missing values or negative intervals are excluded where applicable.

These intervals represent the recorded time between registration and decision. They do not necessarily represent complete case pendency, judicial working time or court efficiency.

## Methodology

### 1. Data Preparation
- Date validation and interval calculation.
- Identification of invalid date records.
- Filtering of eligible records for analysis.
- Preparation of data for statistical and machine learning procedures.

### 2. Descriptive Analysis
- Overall interval statistics.
- Distribution and skewness analysis.
- Case-type level comparisons.
- Examination of interval variability.

### 3. Statistical Analysis
- Kruskal–Wallis test to examine differences across case types.
- Epsilon-squared effect size estimation.
- Mann–Whitney U test for comparison of judge-group categories.
- Additional statistical analyses and diagnostics documented in the analytical notebook.

### 4. Regression Analysis
Regression modelling was used to investigate statistical relationships with registration-to-decision intervals.

Reported model statistics:
- R-squared
- Adjusted R-squared
- F-statistic
- Model significance

Residual diagnostics were also generated.

### 5. Classification
Models evaluated:
- Logistic Regression
- Random Forest
- Most-Frequent Baseline

Evaluation metrics:
- Accuracy
- Balanced Accuracy
- Macro F1-score
- Weighted F1-score

## Results

### Overall Interval Statistics

| Statistic | Value |
|---|---:|
| Mean | 1191.48 days |
| Median | 119 days |
| Standard Deviation | 1768.97 |
| Minimum | 0 days |
| Maximum | 14495 days |
| Q1 | 5 days |
| Q3 | 2063 days |
| IQR | 2058 days |
| Skewness | 1.59 |

The interval distribution is highly dispersed and right-skewed.

### Case-Type Comparison
- Kruskal–Wallis H-statistic: 50510.43
- p-value: < 0.001
- Epsilon-squared: 0.1891
- Sample size: 266914

### Judge-Group Comparison
- Mann–Whitney U-statistic: 3.348631e9
- p-value: < 0.001
- Effect size: -0.1963
- Sample size: 267138

Group definitions and interpretation are documented in the analytical notebook.

### Regression Results

| Metric | Value |
|---|---:|
| Observations | 267164 |
| R-squared | 0.4075 |
| Adjusted R-squared | 0.4072 |
| F-statistic | 860022.3 |

### Classification Results

| Model | Accuracy | Balanced Accuracy | Macro F1 | Weighted F1 |
|---|---:|---:|---:|---:|
| Random Forest | 0.3352 | 0.2007 | 0.1215 | 0.3386 |
| Logistic Regression | 0.0439 | 0.1805 | 0.0905 | 0.0445 |
| Most-Frequent Baseline | 0.4591 | 0.0476 | 0.0300 | 0.2889 |

The Random Forest achieved higher balanced accuracy and macro F1-score than the most-frequent baseline, although its overall accuracy was lower. Classification performance remains limited and requires cautious interpretation.

## Figures Generated
- Interval histogram
- Log-scale interval histogram
- Interval boxplot
- 99th-percentile boxplot
- Log-transformed interval distribution
- 99th-percentile interval distribution
- Case-type interval boxplot
- Dunn–Holm significance heatmap
- Regression residuals versus fitted values
- Regression Q-Q plot
- Regression residual distribution
- Logistic Regression confusion matrix
- Random Forest confusion matrix

## Results Files
- REPORT_overall_interval_statistics.csv
- REPORT_case_type_comparison.csv
- REPORT_full_case_type_summary.csv
- REPORT_statistical_tests.csv
- REPORT_regression_metrics.csv
- REPORT_classification_comparison.csv

## Limitations
- Registration-to-decision intervals do not necessarily measure complete case pendency or judicial efficiency.
- Case-type groups may have unequal sample sizes.
- Statistical associations do not establish causality.
- Classification results are limited and should not be interpreted as reliable predictive deployment performance.
- Data quality and recorded administrative information may influence results.
- Model evaluation and interpretation depend on the modelling methodology and data split documented in the notebook.

## Implementation
The implementation and analytical workflow are documented in the corresponding Jupyter notebook and supporting scripts.

Refer to the project repository for the full implementation, figures and results.

## Libraries
- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- SciPy
- Statsmodels
- Scikit-learn

## Contribution
Member 3: Statistical analysis, interval analysis, statistical modelling, machine learning evaluation and interpretation.

## Project
A Statistical and Machine Learning Study of Judicial Disposal Patterns in the Telangana High Court (2021–2025).
