\# Data Cleaning Rules



\## 1. Missing Values

\- Retain records with missing Customer ID.

\- Retain records with missing Description.

\- Do not invent missing values.



\## 2. Returns and Cancellations

\- Retain negative Quantity records.

\- Flag negative Quantity as potential returns.

\- Flag Invoice values beginning with C as cancellations.

\- Do not delete these records.



\## 3. Price Validation

\- Retain zero or negative Price records.

\- Flag them for investigation.

\- Exclude them from valid sales metrics until reviewed.



\## 4. Duplicate Records

\- Identify duplicate records.

\- Investigate before removing duplicates.

\- Preserve the original staging dataset.



\## 5. Data Types

\- Invoice: String

\- StockCode: String

\- Description: String

\- Quantity: Integer

\- InvoiceDate: Datetime

\- Price: Numeric

\- Customer ID: Nullable Integer

\- Country: String



\## 6. Derived Columns

\- Revenue = Quantity \* Price

\- Add flags for cancellations, returns and invalid prices.



\## 7. Data Preservation

\- Never modify the original Excel workbook.

\- Never overwrite the staging CSV.

\- Save transformed data separately.





\## Duplicate Investigation Findings



\### Cross-sheet duplicates

\- The two source sheets have overlapping transaction dates.

\- 22,202 distinct transaction combinations were found in both sheets.

\- All 22,202 combinations had consistent derived fields.

\- Their occurrence frequencies were identical across the two sheets.



\### Analytical deduplication policy

\- Retain the Year 2010-2011 copy when an exact transaction combination occurs in both sheets.

\- Exclude the matching Year 2009-2010 copy from the analytical dataset.

\- Preserve all original records in staging and transformed datasets.

\- Retain repeated records within the same source sheet until further investigation.

\- Do not remove records merely because Invoice and StockCode match.



\### Validation requirements

\- Record the number of excluded rows.

\- Record excluded rows by source sheet.

\- Verify final analytical row count.

\- Verify that no cross-sheet duplicates remain.

\- Preserve source\_sheet for traceability.



\### Important limitation

This is a source-overlap handling rule based on matching

transaction fields and derived values. It is not proof that

every repeated transaction in the source is erroneous.



