
-- Smart Retail Intelligence Platform
-- 06: Create Reusable Analytical Views
-- Database: smart_retail_db
-- Purpose: Provide reusable datasets for reporting and Power BI.

-- 1. Sales revenue by country
CREATE OR REPLACE VIEW public.vw_sales_by_country AS
SELECT
    country,
    ROUND(SUM(revenue), 2) AS total_revenue
FROM public.retail_transactions
WHERE is_cancellation = FALSE
  AND is_return = FALSE
  AND is_invalid_price = FALSE
GROUP BY country;


-- 2. Monthly sales trends
CREATE OR REPLACE VIEW public.vw_monthly_sales AS
SELECT
    DATE_TRUNC('month', invoice_date)::date AS sales_month,
    ROUND(SUM(revenue), 2) AS monthly_revenue
FROM public.retail_transactions
WHERE is_cancellation = FALSE
  AND is_return = FALSE
  AND is_invalid_price = FALSE
GROUP BY DATE_TRUNC('month', invoice_date);


-- 3. Customer RFM analysis
CREATE OR REPLACE VIEW public.vw_customer_rfm AS
WITH customer_metrics AS (
    SELECT
        customer_id,
        MAX(invoice_date) AS last_purchase_date,
        COUNT(DISTINCT invoice) AS frequency,
        SUM(revenue) AS monetary_value
    FROM public.retail_transactions
    WHERE is_cancellation = FALSE
      AND is_return = FALSE
      AND is_invalid_price = FALSE
      AND customer_id IS NOT NULL
    GROUP BY customer_id
),
analysis_date AS (
    SELECT MAX(invoice_date)::date AS reference_date
    FROM public.retail_transactions
),
rfm_scores AS (
    SELECT
        c.customer_id,
        (a.reference_date - c.last_purchase_date::date) AS recency_days,
        c.frequency,
        ROUND(c.monetary_value, 2) AS monetary_value,

        NTILE(5) OVER (
            ORDER BY
                (a.reference_date - c.last_purchase_date::date) DESC
        ) AS r_score,

        NTILE(5) OVER (
            ORDER BY c.frequency
        ) AS f_score,

        NTILE(5) OVER (
            ORDER BY c.monetary_value
        ) AS m_score

    FROM customer_metrics c
    CROSS JOIN analysis_date a
)
SELECT
    customer_id,
    recency_days,
    frequency,
    monetary_value,
    r_score,
    f_score,
    m_score,
    (r_score + f_score + m_score) AS rfm_total
FROM rfm_scores;


-- 4. Product performance
CREATE OR REPLACE VIEW public.vw_product_performance AS
SELECT
    stock_code,
    MAX(description) AS product_description,
    SUM(quantity) AS total_quantity_sold,
    COUNT(DISTINCT invoice) AS total_orders,
    ROUND(SUM(revenue), 2) AS total_revenue
FROM public.retail_transactions
WHERE is_cancellation = FALSE
  AND is_return = FALSE
  AND is_invalid_price = FALSE
GROUP BY stock_code;


-- 5. Overall business performance summary
CREATE OR REPLACE VIEW public.vw_business_summary AS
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
        COUNT(*) FILTER (WHERE is_cancellation) AS cancellation_records,
        COUNT(*) FILTER (WHERE is_return) AS return_records,
        COUNT(*) FILTER (WHERE is_invalid_price) AS invalid_price_records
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
