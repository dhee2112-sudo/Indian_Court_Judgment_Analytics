# A Statistical and Machine Learning Study of Judicial Disposal Patterns in the Telangana High Court (2021–2025) by Datametric

## Datametric - Team Members
Member 1 - Vanka Mahesh laxmi sai nag - SE24UCSE112

Member 2 - Busam Shikhar Reddy - SE24UCSE111

Member 3 - Sannysetty Dheemanth - SE24UCSE113

## Project Overview

This project investigates judicial disposal patterns in the Telangana High Court using case-level data spanning 2021–2025.

The study examines registration-to-decision intervals, differences across case types, statistical associations, regression modelling and classification performance.

The study is exploratory and observational. It does not establish causation or directly measure the entire pendency of cases.

## Objectives

- Examine registration-to-decision interval distributions.
- Explore differences across case types.
- Perform statistical comparisons.
- Investigate associations between available variables and recorded intervals.
- Develop and evaluate regression and classification models.
- Interpret results and analytical limitations.

## Dataset Source

This project uses data from the **Indian High Court Judgments** dataset, available through the Registry of Open Data on AWS.

- **Official Dataset:** https://registry.opendata.aws/indian-high-court-judgments/
- **Original Dataset Documentation:** https://github.com/vanga/indian-high-court-judgments
- **Source:** eCourts website
- **Licence:** CC-BY-4.0

The project uses the relevant Telangana High Court records covering the period 2021–2025. The dataset was processed and prepared for statistical analysis and machine learning.

## Dataset

- Institution: Telangana High Court
- Study period: 2021–2025
- Original dataset records: 267,905
- Unique CNRs: 267,881

Data cleaning and preprocessing were conducted before analysis. Data-quality issues included placeholder dates, registration-after-decision anomalies, missing judge values and missing case-type prefixes.

The interval studied represents the recorded registration-to-decision interval, not complete case pendency or actual judicial working time.

## Analytical Workflow

1. Data cleaning and preprocessing
2. Date validation and interval construction
3. Exploratory data analysis
4. Descriptive statistics
5. Case-type comparisons
6. Inferential statistical tests
7. Regression modelling
8. Classification modelling
9. Model evaluation and interpretation

## Statistical Analysis

The study includes descriptive statistics and statistical comparisons of registration-to-decision intervals across case types and judge-related groups.

Non-parametric statistical comparisons and effect-size analysis were used as part of the study.

## Machine Learning

Regression and classification experiments were performed using the prepared dataset.

Models were evaluated using the metrics documented in the analysis outputs. Performance was interpreted alongside baseline comparisons and class imbalance.

The results are exploratory and do not establish causal relationships.

## Results

Statistical tables are stored in `results/tables/`.

Visualizations are stored in `results/figures/`.

These directories contain the analysis summaries, model evaluation outputs and figures generated during the project.

## Project Structure

The repository contains the dataset, preprocessing outputs, notebooks, results, visualizations, documentation and team contributions.

## Execution

The project was developed using Python and Jupyter Notebook.

1. Clone or download the repository.
2. Install dependencies using `pip install -r requirements.txt`.
3. Open the notebooks using VS Code or Jupyter.
4. Ensure the required dataset is available at the appropriate project path.
5. Run the required notebook cells in order.

## Libraries

The Python libraries used are documented in `requirements.txt`.

## Limitations

- The study is limited to the available Telangana High Court data.
- Registration-to-decision intervals are not equivalent to complete case pendency.
- Data-quality anomalies and missing information may influence the analyses.
- Case-type differences may reflect several underlying factors.
- Statistical associations do not establish causation.
- Classification metrics must be interpreted alongside baseline performance and class distribution.

## Team Contributions

- Vanka Mahesh laxmi sai nag: Temporal analysis
- Busam Shikhar Reddy: Inferential and statistical analysis
- Sannysetty Dheemanth: Data set preparation and exploration ,Statistical modelling and machine learning

## Academic Use

This project was conducted for academic analysis of judicial case data. Findings should not be treated as standalone evaluations of individual judges or judicial performance.

## Project Presentation

The project presentation provides an overview of the research objective, dataset, methodology, statistical analysis, machine learning experiments, and key findings.

🎥 **Watch the Project Presentation** - https://youtu.be/uyhhMhXeISU?feature=shared
