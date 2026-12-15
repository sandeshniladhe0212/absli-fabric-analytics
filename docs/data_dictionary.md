# Data Dictionary

All IDs are synthetic integer surrogate keys. All amounts are illustrative INR values.

## Dimensions

### dim_customer
- customer_id (PK): synthetic customer key
- customer_name: generated display name
- customer_segment: Retail, SMB, Enterprise, or Wholesale
- city, state: synthetic geography
- signup_date: customer registration date
- is_active: active indicator

### dim_product
- product_id (PK)
- product_name
- category, subcategory
- standard_cost, list_price
- is_active

### dim_supplier
- supplier_id (PK)
- supplier_name
- supplier_category
- city, state
- rating

### dim_employee
- employee_id (PK)
- employee_name
- department_id (FK to dim_department)
- job_title
- hire_date
- employment_status

### dim_warehouse
- warehouse_id (PK)
- warehouse_name
- city, state
- capacity_units

### dim_department
- department_id (PK)
- department_name
- cost_center

### dim_date
- date_key (PK, YYYYMMDD)
- calendar_date
- year, quarter, month, month_name, day_of_month, day_of_week

## Facts

### fact_sales – grain: one product sales line
- sale_id (PK)
- date_key (FK to dim_date)
- customer_id (FK to dim_customer)
- product_id (FK to dim_product)
- employee_id (FK to dim_employee)
- warehouse_id (FK to dim_warehouse)
- quantity, unit_price, discount_amount, tax_amount, net_amount
- sale_status

### fact_purchase – grain: one product purchase line
- purchase_id (PK)
- date_key (FK to dim_date)
- supplier_id (FK to dim_supplier)
- product_id (FK to dim_product)
- employee_id (FK to dim_employee)
- warehouse_id (FK to dim_warehouse)
- quantity, unit_cost, total_cost
- purchase_status

### fact_inventory_snapshot – grain: one generated stock snapshot
- snapshot_id (PK)
- date_key (FK to dim_date)
- product_id (FK to dim_product)
- warehouse_id (FK to dim_warehouse)
- opening_qty, received_qty, sold_qty, closing_qty, reorder_level

### fact_payment – grain: one payment record
- payment_id (PK)
- sale_id (FK to fact_sales.sale_id)
- payment_date_key (FK to dim_date)
- amount, payment_method, payment_status

### fact_shipment – grain: one shipment record
- shipment_id (PK)
- sale_id (FK to fact_sales.sale_id)
- date_key (FK to dim_date)
- warehouse_id (FK to dim_warehouse)
- carrier, shipped_qty, delivery_status

### fact_finance_transaction – grain: one illustrative finance posting
- finance_transaction_id (PK)
- date_key (FK to dim_date)
- department_id (FK to dim_department)
- employee_id (FK to dim_employee)
- transaction_type, account_code
- reference_domain, reference_id
- debit_amount, credit_amount, description

## Modeling cautions
- Payments and shipments intentionally reference only a subset of sales IDs.
- Finance postings are illustrative and are not guaranteed to balance.
- Inventory snapshots use a unique snapshot_id; product/warehouse/date combinations are not guaranteed unique.
