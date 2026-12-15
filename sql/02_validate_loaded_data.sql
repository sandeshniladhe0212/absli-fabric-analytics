-- Run after importing all generated CSV files into schema absli.
SET NOCOUNT ON;

SELECT 'dim_customer' AS table_name, COUNT_BIG(*) AS row_count FROM absli.dim_customer
UNION ALL SELECT 'dim_product', COUNT_BIG(*) FROM absli.dim_product
UNION ALL SELECT 'dim_supplier', COUNT_BIG(*) FROM absli.dim_supplier
UNION ALL SELECT 'dim_employee', COUNT_BIG(*) FROM absli.dim_employee
UNION ALL SELECT 'dim_warehouse', COUNT_BIG(*) FROM absli.dim_warehouse
UNION ALL SELECT 'dim_department', COUNT_BIG(*) FROM absli.dim_department
UNION ALL SELECT 'dim_date', COUNT_BIG(*) FROM absli.dim_date
UNION ALL SELECT 'fact_sales', COUNT_BIG(*) FROM absli.fact_sales
UNION ALL SELECT 'fact_purchase', COUNT_BIG(*) FROM absli.fact_purchase
UNION ALL SELECT 'fact_inventory_snapshot', COUNT_BIG(*) FROM absli.fact_inventory_snapshot
UNION ALL SELECT 'fact_payment', COUNT_BIG(*) FROM absli.fact_payment
UNION ALL SELECT 'fact_shipment', COUNT_BIG(*) FROM absli.fact_shipment
UNION ALL SELECT 'fact_finance_transaction', COUNT_BIG(*) FROM absli.fact_finance_transaction;

-- Foreign-key orphan checks (expected result: zero rows for each query).
SELECT s.sale_id FROM absli.fact_sales s
LEFT JOIN absli.dim_customer c ON s.customer_id=c.customer_id
WHERE c.customer_id IS NULL;

SELECT p.purchase_id FROM absli.fact_purchase p
LEFT JOIN absli.dim_supplier s ON p.supplier_id=s.supplier_id
WHERE s.supplier_id IS NULL;

SELECT p.payment_id FROM absli.fact_payment p
LEFT JOIN absli.fact_sales s ON p.sale_id=s.sale_id
WHERE s.sale_id IS NULL;

SELECT sh.shipment_id FROM absli.fact_shipment sh
LEFT JOIN absli.fact_sales s ON sh.sale_id=s.sale_id
WHERE s.sale_id IS NULL;
