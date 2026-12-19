
-- Smart Retail Intelligence Platform
-- 05: Business Performance Summary
-- Purpose: Generate consolidated business KPIs and data quality metrics.

WITH sales_summary AS (
    SELECT
        ROUND(SUM(revenue), 2) AS total_revenue,
        COUNT(DISTINCT invoice) AS total_orders,
        COUNT(DISTINCT customer_id) AS unique_customers,
        SUM(quantity) AS units_sold
    FROM public.retail_transactions
    WHERE is_cancellation = FALSE
      AND is_return = FALSE
      AND is_invalid_price = FALSE
),
data_quality AS (
    SELECT
        COUNT(*) FILTER (
            WHERE is_cancellation = TRUE
        ) AS cancellation_records,

        COUNT(*) FILTER (
            WHERE is_return = TRUE
        ) AS return_records,

        COUNT(*) FILTER (
            WHERE is_invalid_price = TRUE
        ) AS invalid_price_records

    FROM public.retail_transactions
)
SELECT
    s.total_revenue,
    s.total_orders,
    s.unique_customers,
    s.units_sold,
    ROUND(
        s.total_revenue / NULLIF(s.total_orders, 0),
        2
    ) AS average_order_value,
    d.cancellation_records,
    d.return_records,
    d.invalid_price_records
FROM sales_summary s
CROSS JOIN data_quality d;
