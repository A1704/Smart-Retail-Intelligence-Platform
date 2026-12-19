

\# Online Retail II — Initial Data Profile



\## 1. Dataset Source

UCI Machine Learning Repository — Online Retail II.



\## 2. Dataset Structure

\- Source format: Excel (.xlsx)

\- Sheets: Year 2009-2010, Year 2010-2011

\- Total records: 1,067,371

\- Total columns: 8



\## 3. Columns

\- Invoice

\- StockCode

\- Description

\- Quantity

\- InvoiceDate

\- Price

\- Customer ID

\- Country



\## 4. Initial Data Quality Findings



| Issue | Affected Rows |

|---|---:|

| Missing Description | 4,382 |

| Missing Customer ID | 243,007 |

| Exact duplicate rows | 12,133 |

| Negative Quantity | 22,950 |

| Zero or negative Price | 6,207 |

| Invoice IDs starting with C | 19,494 |



These are row-level counts. Categories may overlap.



\## 5. Initial Observations



\- Invoice identifiers contain both numeric-looking values and cancellation prefixes.

\- Customer ID contains missing values.

\- Negative quantities may indicate returns.

\- Non-positive prices require further investigation.

\- Duplicate records require investigation before removal.



\## 6. Initial Data Engineering Plan



1\. Ingest both Excel sheets.

2\. Preserve the original raw dataset.

3\. Standardize column names and data types.

4\. Investigate duplicates and missing values.

5\. Identify cancellations and returns.

6\. Apply documented cleaning rules.

7\. Load validated data into PostgreSQL.



\## 7. Important Note



No records have been deleted or modified during initial profiling.



