\# System Architecture



\## Overview



The Smart Retail Intelligence Platform follows a batch-oriented data engineering architecture. It transforms raw Excel transactions into validated analytical data, stores the results in PostgreSQL, and exposes business metrics through Power BI.



\## Architecture Flow



```text

UCI Online Retail II Dataset

&#x20;          |

&#x20;          v

&#x20;     Raw Excel File

&#x20;          |

&#x20;          v

&#x20;   Python Ingestion

&#x20;          |

&#x20;          v

&#x20;     Staging CSV

&#x20;          |

&#x20;          v

&#x20;Python Transformation

&#x20;          |

&#x20;          v

&#x20;Transformed Dataset

&#x20;          |

&#x20;          v

&#x20;Data Quality \& Duplicate Analysis

&#x20;          |

&#x20;          v

&#x20;   Analytical Dataset

&#x20;          |

&#x20;          v

&#x20;      PostgreSQL

&#x20;          |

&#x20;          v

&#x20;    SQL Analytical Views

&#x20;          |

&#x20;          v

&#x20;       Power BI

&#x20;          |

&#x20;          v

&#x20;Business Intelligence Reports

```



\## Pipeline Components



\### 1. Source Layer

The original Online Retail II Excel workbook contains two worksheets covering different transaction periods.



\### 2. Ingestion Layer

Python and Pandas read both worksheets, standardize the initial data types, add source-sheet information, and combine the records into a staging CSV.



\### 3. Transformation Layer

The transformation script standardizes fields and creates derived columns, including revenue and data-quality flags.



\### 4. Data Quality Layer

Separate validation and investigation scripts examine missing values, cancellations, returns, invalid prices, exact duplicates, and cross-sheet overlap.



\### 5. Analytical Dataset Layer

A documented source-precedence rule handles exact transaction combinations appearing across both worksheets. The original staging and transformed datasets remain preserved.



\### 6. Database Layer

The analytical CSV is loaded into PostgreSQL in batches. PostgreSQL stores the records in the `retail\_transactions` table.



\### 7. Analytics Layer

SQL queries calculate business metrics and create five analytical views:



\- `vw\_sales\_by\_country`

\- `vw\_monthly\_sales`

\- `vw\_customer\_rfm`

\- `vw\_product\_performance`

\- `vw\_business\_summary`



\### 8. Reporting Layer

Power BI connects to the PostgreSQL analytical views and presents three report pages:



\- Executive Overview

\- Customer Intelligence

\- Product \& Geography



\## Design Considerations



\- Preserve raw and staging data for traceability.

\- Validate data at multiple pipeline stages.

\- Investigate duplicates before excluding records.

\- Separate data preparation from business reporting.

\- Use PostgreSQL views to provide reusable analytical datasets.



\## Future Architecture Improvements



\- Schedule batch execution using Apache Airflow.

\- Introduce automated pipeline monitoring and alerting.

\- Implement incremental data loading.

\- Add automated data-quality testing.

