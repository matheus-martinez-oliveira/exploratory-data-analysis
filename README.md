# E-Commerce Sales Exploratory Data Analysis

[![CI](https://github.com/matheusmartinez776/exploratory-data-analysis/actions/workflows/ci.yml/badge.svg)](https://github.com/matheusmartinez776/exploratory-data-analysis/actions/workflows/ci.yml)

An AI-assisted learning portfolio project exploring real online retail transactions with Python, Pandas, NumPy and Matplotlib.

## Business problem

Which months, countries and product codes contribute most to gross sales? What are order volume, average order value and identifiable customer counts?

## Dataset

Chen, D. (2015). Online Retail [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C5BW33. CC BY 4.0. 541,909 invoice lines, December 2010 to December 2011. Download the workbook from https://archive.ics.uci.edu/dataset/352/online-retail and save as data/Online Retail.xlsx. Raw data is not committed.

## Run

Python 3.12 recommended.

```sh
pip install -r requirements.txt
python analysis.py "data/Online Retail.xlsx"
python -m unittest discover -s tests -v
```

Open the notebook from the repository root for an interactive walkthrough. Outputs include JSON KPIs, CSV summaries and three charts.

## Method and limitations

Gross sales include positive quantity and price lines with valid invoice/date, excluding cancellation invoices. This is not net revenue or profit. Missing customer IDs remain in sales totals but are excluded from known customer counts. Exact duplicates are reported, not automatically removed because repeated lines may be legitimate. December 2011 is incomplete. Product codes may include non-merchandise charges. No causal claims or forecasts are made. Results must be generated from the actual workbook; synthetic tests do not establish business findings.


## Automated analysis

The CI workflow downloads the original UCI workbook, runs unit tests, checks row count and revenue reconciliation, and uploads CSV, JSON and PNG outputs as the `retail-analysis` artifact. Results are pending verification.
