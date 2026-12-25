# data-lab
Python data pipelines into SQL Server: cleaning, validation, star schema.

## Star schema
One row per invoice line, meaning one product entry on a sales invoice, as recorded in the Online Retail II transaction file.



## Data problems found (15 Dec 2026)

| # | Problem | Rows | % of 1,067,371 |
| --- | --- | --- | --- |
| 1 | Blank Customer ID | 243,007 | 22.8% |
| 2 | Cancellations (Invoice starts with "C") and negative quantities; some negatives are not cancellations | 19,494 cancellations, 22,950 negative | 1.8%, 2.2% |
| 3 | Exact duplicate rows | 34,335 | 3.2% |

Also: 6,207 rows with Price <= 0; 4,382 blank Descriptions.
After cleaning: 779,425 rows (27% removed).