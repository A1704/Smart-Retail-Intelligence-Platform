
-- Smart Retail Intelligence Platform
-- 03: Customer Analysis
-- Purpose: Analyze customer revenue, order value and RFM segments.

-- 1. Top 10 customers by total revenue
SELECT
    customer_id,
    COUNT(DISTINCT invoice) AS total_orders,
    ROUND(SUM(revenue), 2) AS total_revenue
FROM public.retail_transactions
WHERE is_cancellation = FALSE
  AND is_return = FALSE
  AND is_invalid_price = FALSE
  AND customer_id IS NOT NULL
GROUP BY customer_id
ORDER BY total_revenue DESC
LIMIT 10;


-- 2. Average Order Value (AOV) by customer
WITH customer_orders AS (
    SELECT
        customer_id,
        invoice,
        SUM(revenue) AS order_revenue
    FROM public.retail_transactions
    WHERE is_cancellation = FALSE
      AND is_return = FALSE
      AND is_invalid_price = FALSE
      AND customer_id IS NOT NULL
    GROUP BY customer_id, invoice
),
customer_aov AS (
    SELECT
        customer_id,
        COUNT(*) AS total_orders,
        SUM(order_revenue) AS total_revenue,
        AVG(order_revenue) AS average_order_value
    FROM customer_orders
    GROUP BY customer_id
    HAVING COUNT(*) >= 5
)
SELECT
    customer_id,
    total_orders,
    ROUND(total_revenue, 2) AS total_revenue,
    ROUND(average_order_value, 2) AS average_order_value
FROM customer_aov
ORDER BY average_order_value DESC
LIMIT 10;


-- 3. RFM metrics for customers
-- Reference date is the latest transaction date in the dataset.
WITH customer_rfm AS (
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
)
SELECT
    c.customer_id,
    (a.reference_date - c.last_purchase_date::date) AS recency_days,
    c.frequency,
    ROUND(c.monetary_value, 2) AS monetary_value
FROM customer_rfm c
CROSS JOIN analysis_date a
ORDER BY monetary_value DESC
LIMIT 15;


-- 4. RFM scoring and customer distribution
-- NTILE(5) divides customers into five approximately equal groups.
-- Higher scores represent better recency, frequency and monetary value.

WITH customer_rfm AS (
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

    FROM customer_rfm c
    CROSS JOIN analysis_date a
)
SELECT
    r_score,
    f_score,
    m_score,
    COUNT(*) AS customer_count
FROM rfm_scores
GROUP BY r_score, f_score, m_score
ORDER BY r_score DESC, f_score DESC, m_score DESC;
