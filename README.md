\# Smart Retail Intelligence Platform



A data engineering portfolio project that transforms raw retail transaction data into a structured, analytics-ready dataset and delivers business insights through PostgreSQL and Power BI.



\## Project Overview



This project uses the \*\*UCI Online Retail II\*\* dataset, containing transactions from a UK-based online retailer across two time periods.



The platform demonstrates an end-to-end data workflow:



\- Raw data inspection and profiling

\- Data ingestion and consolidation

\- Data quality checks and transformation

\- Duplicate investigation and controlled deduplication

\- PostgreSQL data storage

\- SQL-based business analytics

\- Analytical views for reporting

\- Power BI dashboard development



\## Technology Stack



\- \*\*Python:\*\* Data ingestion, transformation, validation and analysis

\- \*\*Pandas and NumPy:\*\* Data processing

\- \*\*PostgreSQL:\*\* Relational database and analytical queries

\- \*\*SQL:\*\* Business analysis and analytical views

\- \*\*Power BI:\*\* Interactive business intelligence dashboards

\- \*\*Git and GitHub:\*\* Version control and project documentation



\## Data Pipeline



1\. \*\*Data Source:\*\* Load the two worksheets from the Online Retail II Excel workbook.

2\. \*\*Ingestion:\*\* Combine both worksheets into a staging CSV while retaining the source worksheet information.

3\. \*\*Transformation:\*\* Standardize data types and create revenue and data-quality flags.

4\. \*\*Data Quality Analysis:\*\* Investigate missing values, cancellations, returns, invalid prices and duplicate records.

5\. \*\*Analytical Dataset:\*\* Apply a documented cross-sheet duplicate-handling policy while preserving the original staging and transformed datasets.

6\. \*\*Database Loading:\*\* Load the analytical dataset into PostgreSQL.

7\. \*\*SQL Analytics:\*\* Analyse sales, customers, products and business performance.

8\. \*\*Reporting:\*\* Connect Power BI to PostgreSQL analytical views.



\## Key Project Results



\- 1,067,371 source transaction rows ingested.

\- 1,044,848 rows in the final analytical dataset.

\- 1,044,848 records loaded into PostgreSQL.

\- Five analytical SQL views created and validated.

\- Three Power BI report pages developed:

&#x20; - Executive Overview

&#x20; - Customer Intelligence

&#x20; - Product \& Geography



\## Power BI Report



The report contains business performance KPIs, monthly revenue trends, country-level sales, customer RFM analysis and product performance.



The Power BI report is saved as:



`Smart\_Retail\_Intelligence\_Platform.pbix`

### Dashboard Preview

#### Executive Overview
![Executive Overview](docs/screenshots/executive_overview.png)

#### Customer Intelligence
![Customer Intelligence](docs/screenshots/customer_intelligence.png)

#### Product & Geography
![Product & Geography](docs/screenshots/product_geography.png)

\## Data Quality and Business Rules



The project preserves the original staging and transformed records.



Important decisions include:



\- Missing customer IDs and descriptions are retained.

\- Negative quantities are flagged as potential returns.

\- Cancellation invoices are identified and retained.

\- Zero or negative prices are flagged for investigation.

\- Repeated invoice-product combinations are not automatically treated as duplicate transactions.

\- Cross-sheet duplicate handling follows a documented source-precedence policy.



See \[Data Profile](docs/data\_profile.md) and \[Cleaning Rules](docs/cleaning\_rules.md) for details.



\## Dataset Limitation



The source dataset contains transaction records, not inventory snapshots. Therefore, this project analyses sales and customer behaviour; it does not calculate actual stock-on-hand levels.




## Project Structure

Smart-Retail-Intelligence-Platform/
├── docs/
├── src/
├── sql/
├── Smart_Retail_Intelligence_Platform.pbix
├── .gitignore
└── README.md




\## Future Improvements



\- Automate pipeline scheduling with Apache Airflow.

\- Add automated data-quality tests.

\- Improve incremental data loading.

\- Expand analytical reporting and monitoring.



\## Author



Developed as a Data Engineering and Business Intelligence portfolio project.

