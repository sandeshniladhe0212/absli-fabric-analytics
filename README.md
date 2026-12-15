# ABSLI Fabric Analytics – Milestone 2

Enterprise synthetic business dataset for Microsoft Fabric, generated with Python and modeled/validated with SQL.

## Scope
Six domains: Sales, Procurement, Inventory, Finance, Supply Chain, and HR.

## Architecture
Python generator → CSV source extracts → SQL Server-compatible relational DDL/validation → Microsoft Fabric Bronze → Silver → Gold → Power BI.

## Exact row target
The generator creates exactly 1,000,000 rows across 13 tables (including dimensions).

| Table | Rows |
|---|---:|
| dim_customer | 10,000 |
| dim_product | 2,000 |
| dim_supplier | 500 |
| dim_employee | 200 |
| dim_warehouse | 20 |
| dim_department | 12 |
| dim_date | 1,096 |
| fact_sales | 500,000 |
| fact_purchase | 100,000 |
| fact_inventory_snapshot | 150,000 |
| fact_payment | 100,000 |
| fact_shipment | 50,000 |
| fact_finance_transaction | 86,172 |
| **Total** | **1,000,000** |

## Requirements
- Python 3.11+
- No third-party Python packages required for generation.
- SQL Server / Azure SQL is optional for running the SQL scripts. The CSVs can later be ingested directly into Fabric.

## Generate the data
From the repository root:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python data_generator/generate_data.py --output data/generated --seed 42
```

The generator writes one CSV per table and a `generation_manifest.json` containing row counts and file sizes.

## Validate the generated files
```powershell
python data_generator/validate_data.py --input data/generated
```

## SQL
Run `sql/01_create_schema_and_tables.sql` in SQL Server to create the relational staging model.
Run `sql/02_validate_loaded_data.sql` after importing the generated CSVs into the `absli` schema.

## Important modeling notes
- All data is synthetic and is not intended to represent actual ABSLI customers, employees, suppliers, or financial results.
- Monetary values are illustrative INR amounts.
- `fact_sales` is at sales-line/transaction grain: one row represents one product sold in one transaction.
- `fact_purchase` is at purchase-line grain.
- `fact_inventory_snapshot` is one product/warehouse/date snapshot per generated row; repeated combinations are possible in this starter dataset. Use `snapshot_id` as its primary key.
- Payments and shipments link to a subset of sales transactions using `sale_id`.
- Finance references are illustrative subledger references; they are not a balanced general ledger. The debit/credit fields are provided for analytics exercises, not statutory accounting.

## Next milestone
In Milestone 3, create Fabric Bronze and Silver Lakehouses and ingest these CSV extracts with metadata-driven pipelines.
