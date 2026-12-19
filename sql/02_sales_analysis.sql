
-- Smart Retail Intelligence Platform
-- 02: Sales Analysis
-- Purpose: Analyze revenue by country and monthly sales trends.
-- Note: Revenue represents positive sales, excluding cancellations,
-- returns and invalid-price records. It is not net revenue after returns.

-- 1. Top 10 countries by revenue
SELECT
    country,
    ROUND(SUM(revenue), 2) AS total_revenue
FROM public.retail_transactions
WHERE is_cancellation = FALSE
  AND is_return = FALSE
  AND is_invalid_price = FALSE
GROUP BY country
ORDER BY total_revenue DESC
LIMIT 10;


-- 2. Revenue contribution by country (top 5)
WITH country_revenue AS (
    SELECT
        country,
        SUM(revenue) AS total_revenue
    FROM public.retail_transactions
    WHERE is_cancellation = FALSE
      AND is_return = FALSE
      AND is_invalid_price = FALSE
    GROUP BY country
)
SELECT
    country,
    ROUND(total_revenue, 2) AS total_revenue,
    ROUND(
        total_revenue * 100.0 / SUM(total_revenue) OVER (),
        2
    ) AS revenue_percentage
FROM country_revenue
ORDER BY total_revenue DESC
LIMIT 5;


-- 3. Monthly revenue trends
SELECT
    DATE_TRUNC('month', invoice_date)::date AS sales_month,
    ROUND(SUM(revenue), 2) AS monthly_revenue
FROM public.retail_transactions
WHERE is_cancellation = FALSE
  AND is_return = FALSE
  AND is_invalid_price = FALSE
GROUP BY DATE_TRUNC('month', invoice_date)
ORDER BY sales_month;
