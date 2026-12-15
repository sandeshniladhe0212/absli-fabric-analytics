# KPI Definitions – Starter Version

All definitions must be confirmed with business owners before production use.

| KPI | Starter definition | Source |
|---|---|---|
| Gross sales | SUM(quantity * unit_price) | fact_sales |
| Discount value | SUM(discount_amount) | fact_sales |
| Net sales | SUM(net_amount) | fact_sales |
| Units sold | SUM(quantity) | fact_sales |
| Average selling price | Net sales / units sold | fact_sales |
| Purchase value | SUM(total_cost) | fact_purchase |
| Payment value | SUM(amount) for successful payments | fact_payment |
| Shipment count | COUNT(shipment_id) | fact_shipment |
| Delivered shipments | Count where delivery_status = 'Delivered' | fact_shipment |
| Delivery rate | Delivered shipments / shipment count | fact_shipment |
| Low-stock rows | Count where closing_qty < reorder_level | fact_inventory_snapshot |
| Finance debit | SUM(debit_amount) | fact_finance_transaction |
| Finance credit | SUM(credit_amount) | fact_finance_transaction |
| Employee headcount | Count active employees | dim_employee |

## Important
These are learning definitions. For example, payment value is not automatically equal to sales value because payment records cover only a subset of sales. Net sales treatment, tax, returns, cancellations, and accounting recognition need business-owner confirmation.
