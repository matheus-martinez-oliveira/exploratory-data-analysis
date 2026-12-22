# E-Commerce Sales Exploratory Data Analysis

[![CI](https://github.com/matheus-martinez-oliveira/exploratory-data-analysis/actions/workflows/ci.yml/badge.svg)](https://github.com/matheus-martinez-oliveira/exploratory-data-analysis/actions/workflows/ci.yml)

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

The CI workflow downloads the original UCI workbook, runs unit tests, checks row count and revenue reconciliation, and uploads CSV, JSON and PNG outputs as the `retail-analysis` artifact. The first run completed successfully: [verified execution and logs](https://github.com/matheus-martinez-oliveira/exploratory-data-analysis/actions/runs/49044804014). Both unit tests passed, the original workbook row count and monthly revenue reconciliation passed, and seven output files were uploaded.

## Verified results

| KPI | Value |
| --- | ---: |
| Gross eligible sales | GBP 10,666,684.54 |
| Orders | 19,960 |
| Known customers | 4,338 |
| Average order value | GBP 534.40 |
| Units | 5,588,376 |

Of 541,909 original lines, 530,104 were eligible and 11,805 excluded. There were 5,268 exact duplicates, 135,080 missing customer IDs and 9,288 cancellation lines; these categories may overlap.

### Business insights

- November 2011 was the highest revenue month (GBP 1,509,496.33). September through November showed increasing sales. Investigate inventory and campaign planning ahead of this period; one annual cycle cannot establish recurring seasonality. December 2011 is incomplete.
- The UK contributed GBP 9,025,222.08 (84.6% of gross eligible sales). Investigate the Netherlands, Ireland (EIRE) and Germany as potential diversification markets, considering costs and margins.
- DOT, 22423 and 23843 led the stock-code ranking. Separate non-merchandise charges before making inventory decisions.
- Missing customer IDs limit customer-level analysis. Improve identification completeness before segmentation.

[Download the seven generated outputs, including three PNG charts](https://github.com/matheus-martinez-oliveira/exploratory-data-analysis/actions/runs/49044804014/artifacts/16645684679) (GitHub sign-in and artifact retention apply). Findings are based on the CSV and JSON values printed in the verified run logs; the PNG files were checked for existence and nonzero size by CI, not visually inspected.
