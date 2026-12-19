\# Business Insights



\## Overview



This document summarizes the key findings obtained from analysing the Smart Retail Intelligence Platform's analytical dataset using PostgreSQL.



\## 1. Overall Business Performance



| Metric | Result |

|---|---:|

| Positive Sales Revenue | £20,533,741.92 |

| Orders | 40,077 |

| Customers | 5,878 |

| Units Sold | 11,239,346 |

| Average Order Value | £512.36 |

| Cancellation Records | 19,165 |

| Return Records | 22,557 |

| Invalid Price Records | 6,029 |



\*\*Interpretation:\*\* The dataset contains substantial transaction activity across multiple countries. The reported revenue represents filtered positive sales, not net revenue after deducting returns.



\## 2. Geographic Sales Performance



The United Kingdom contributes approximately 85.06% of positive-sales revenue.



Top countries by revenue:



| Country | Revenue |

|---|---:|

| United Kingdom | £17,465,896.34 |

| EIRE | £659,149.00 |

| Netherlands | £554,039.74 |

| Germany | £425,578.38 |

| France | £350,654.18 |



\*\*Interpretation:\*\* Sales are heavily concentrated in the UK, while several European markets contribute additional revenue.



\## 3. Monthly Sales Trends



The highest monthly revenue periods in the analysis include:



| Month | Revenue |

|---|---:|

| November 2011 | £1,509,496.33 |

| November 2010 | £1,470,272.48 |

| October 2010 | £1,165,483.91 |

| October 2011 | £1,154,979.30 |

| September 2011 | £1,058,590.17 |



\*\*Interpretation:\*\* November shows strong sales activity in both observed years.



\*\*Data limitation:\*\* December 2009 and December 2011 are incomplete periods, with the available December data ending on December 9. They should not be compared directly with complete months.



\## 4. Customer Analysis



The customer analysis uses RFM (Recency, Frequency and Monetary Value) segmentation.



\- 5,878 customers were included in the RFM analysis.

\- 473 customers received the highest combined RFM score of 15.

\- 392 customers received the lowest combined RFM score of 3.



\*\*Interpretation:\*\* RFM scoring helps distinguish customers based on transaction recency, purchase frequency and monetary contribution. These scores are relative quintile-based measures, not definitive predictions of future customer behaviour.



\## 5. Product Performance



Key product findings include:



\- REGENCY CAKESTAND 3 TIER was the highest-revenue physical product in the leading product analysis, generating £331,084.27.

\- WHITE HANGING HEART T-LIGHT HOLDER recorded the highest quantity among the products analysed, with 94,323 units.

\- PAPER CRAFT, LITTLE BIRDIE recorded an unusually high quantity of 80,995 units on a single invoice.



\*\*Interpretation:\*\* Product revenue and quantity sold provide different perspectives on product performance. Unusual transaction quantities should be investigated before drawing business conclusions.



Manual, postage and service-related stock codes are excluded from physical-product comparisons.



\## 6. Data Quality Findings



The original dataset contained:



\- Missing customer IDs and descriptions.

\- Negative quantities.

\- Cancellation invoice records.

\- Zero or negative prices.

\- Repeated transaction combinations and cross-sheet overlap.



These issues were investigated and handled using documented rules rather than indiscriminate deletion.



\## 7. Business Recommendations



1\. Monitor UK revenue concentration and evaluate opportunities in other markets.

2\. Track monthly sales trends while accounting for incomplete reporting periods.

3\. Use RFM segmentation to support customer retention and engagement strategies.

4\. Review unusual product quantities and transaction patterns.

5\. Monitor returns, cancellations and invalid prices as separate data-quality and operational indicators.



\## 8. Metric Definitions and Limitations



\- Positive Sales Revenue excludes cancellation records, negative-quantity records and invalid-price records.

\- Average Order Value is calculated using the project's filtered revenue and order definition.

\- Cancellation and return record counts are transaction-row counts, not necessarily distinct invoices.

\- Data-quality categories may overlap.

\- The source dataset contains transaction history, not inventory snapshots.

\- These findings describe the available historical dataset and should not be treated as forecasts.

