
-- Smart Retail Intelligence Platform
-- 04: Product Performance Analysis
-- Purpose: Identify top products by revenue, quantity and order frequency.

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
GROUP BY stock_code
ORDER BY total_revenue DESC
LIMIT 15;
