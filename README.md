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


## designing the Rules 
1- stoc_code 
    a. stock code should start with a number 
    b. stock code should have a leng that is  equal to or greater than 5
    c. proper stock code format should start eith a number and not in test or single letter format

2- description 
    a. description of a product should not be NUll

3. quantity
    a. all quantity <0  should have a C as the starting of the Invoice
    b. all quantity >=0 shold start with a digit 

4. country
    a. validate theat the inserted is a proper country  Bermuda    not a country , European Community  , RSA

5. invoice 
    a. invoice date InvoiceDate before 2009-12-01, or on or after 2011-12-10

    StockCode: df[column].str.match(r"^\d{5}") gives True for good rows. Flip it with ~.
Cancel: df["Invoice"].str.startswith("C") is one mask and df["Quantity"] < 0 is the other. Build the 2 failure cases and join them with |. Put brackets around each part.
Country: df["Country"].isin(bad_values).