
-- Smart Retail Intelligence Platform
-- 01: Database Validation
-- Purpose: Verify record counts, source distribution and primary key integrity.

-- 1. Total records and basic business data checks
SELECT
    COUNT(*) AS total_records,
    COUNT(DISTINCT invoice) AS unique_invoices,
    COUNT(*) FILTER (WHERE is_cancellation) AS cancellation_records,
    COUNT(*) FILTER (WHERE is_return) AS return_records,
    COUNT(*) FILTER (WHERE customer_id IS NULL) AS missing_customers
FROM public.retail_transactions;

-- 2. Records by source sheet and transaction ID uniqueness
SELECT
    source_sheet,
    COUNT(*) AS total_records,
    COUNT(DISTINCT transaction_id) AS unique_transaction_ids,
    MIN(transaction_id) AS first_id,
    MAX(transaction_id) AS last_id
FROM public.retail_transactions
GROUP BY source_sheet
ORDER BY source_sheet;
