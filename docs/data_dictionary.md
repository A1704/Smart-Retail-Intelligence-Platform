\# Data Dictionary



\## 1. Source Dataset Fields



The original UCI Online Retail II dataset contains the following fields:



| Column | Description |

|---|---|

| Invoice | Invoice number identifying a transaction. |

| StockCode | Product or service identifier. |

| Description | Product or service description. |

| Quantity | Number of units purchased or returned. |

| InvoiceDate | Date and time of the transaction. |

| Price | Unit price in the dataset's currency (GBP). |

| Customer ID | Customer identifier; may be missing. |

| Country | Customer's country. |



\## 2. Ingestion Field



| Column | Description |

|---|---|

| source\_sheet | Original Excel worksheet from which the record was loaded. |



\## 3. Transformation Fields



| Column | Description |

|---|---|

| is\_cancellation | Boolean flag identifying invoice numbers beginning with `C`. |

| is\_return | Boolean flag identifying transactions with negative quantities. |

| is\_invalid\_price | Boolean flag identifying zero or negative prices. |

| has\_missing\_customer | Boolean flag identifying missing customer IDs. |

| has\_missing\_description | Boolean flag identifying missing descriptions. |

| Revenue | Calculated as Quantity multiplied by Price. |



\## 4. Database Field



| Column | Description |

|---|---|

| transaction\_id | PostgreSQL-generated unique identifier for each loaded analytical record. |



The PostgreSQL table also uses lowercase snake\_case names for the source and transformation fields.



\## 5. Important Interpretation Notes



\- Negative quantities may represent returned goods; they are not automatically removed.

\- Invoice numbers beginning with `C` are flagged as cancellations.

\- Missing customer IDs are retained because the transaction can still provide useful sales information.

\- Revenue is a calculated transaction-line value, not necessarily recognized net revenue.

\- Business revenue reporting applies additional filters to exclude cancellations, returns and invalid-price records.

\- The source dataset does not contain inventory or stock-on-hand information.



\## 6. Data Grain



The analytical dataset is maintained at transaction-line level. Each row represents a recorded invoice line, rather than one complete invoice or one aggregated product record.

