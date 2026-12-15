#!/usr/bin/env python3
"""Validate generated CSV row counts, primary-key uniqueness, and selected foreign keys."""
import argparse, csv, json
from pathlib import Path

EXPECTED = {
    "dim_customer":10000, "dim_product":2000, "dim_supplier":500,
    "dim_employee":200, "dim_warehouse":20, "dim_department":12,
    "dim_date":1096, "fact_sales":500000, "fact_purchase":100000,
    "fact_inventory_snapshot":150000, "fact_payment":100000,
    "fact_shipment":50000, "fact_finance_transaction":86172
}
PK = {
    "dim_customer":"customer_id","dim_product":"product_id","dim_supplier":"supplier_id",
    "dim_employee":"employee_id","dim_warehouse":"warehouse_id","dim_department":"department_id",
    "dim_date":"date_key","fact_sales":"sale_id","fact_purchase":"purchase_id",
    "fact_inventory_snapshot":"snapshot_id","fact_payment":"payment_id",
    "fact_shipment":"shipment_id","fact_finance_transaction":"finance_transaction_id"
}

def load_column(path, col):
    with path.open(newline="", encoding="utf-8-sig") as f:
        return [row[col] for row in csv.DictReader(f)]

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--input",default="data/generated")
    args=p.parse_args()
    folder=Path(args.input)
    errors=[]
    counts={}
    keysets={}
    for table, expected in EXPECTED.items():
        path=folder/f"{table}.csv"
        if not path.exists():
            errors.append(f"Missing file: {path}")
            continue
        with path.open(newline="",encoding="utf-8-sig") as f:
            reader=csv.DictReader(f)
            pk=PK[table]
            seen=set()
            count=0
            for row in reader:
                count+=1
                value=row[pk]
                if not value:
                    errors.append(f"{table}: null {pk} at row {count+1}")
                elif value in seen:
                    errors.append(f"{table}: duplicate {pk}={value}")
                    break
                seen.add(value)
            counts[table]=count
            keysets[table]=seen
            if count != expected:
                errors.append(f"{table}: expected {expected}, got {count}")
    fk_checks=[
        ("fact_sales","customer_id","dim_customer"),
        ("fact_sales","product_id","dim_product"),
        ("fact_sales","employee_id","dim_employee"),
        ("fact_sales","warehouse_id","dim_warehouse"),
        ("fact_sales","date_key","dim_date"),
        ("fact_purchase","supplier_id","dim_supplier"),
        ("fact_purchase","product_id","dim_product"),
        ("fact_purchase","date_key","dim_date"),
        ("fact_payment","sale_id","fact_sales"),
        ("fact_shipment","sale_id","fact_sales"),
        ("fact_finance_transaction","department_id","dim_department"),
    ]
    for child,col,parent in fk_checks:
        path=folder/f"{child}.csv"
        if not path.exists() or parent not in keysets: continue
        with path.open(newline="",encoding="utf-8-sig") as f:
            for n,row in enumerate(csv.DictReader(f),start=2):
                if row[col] not in keysets[parent]:
                    errors.append(f"{child}.{col} invalid value {row[col]} at CSV line {n}")
                    break
    total=sum(counts.values())
    print(json.dumps({"table_counts":counts,"total_rows":total,"errors":errors},indent=2))
    if errors: raise SystemExit(1)
    print("PASS: row counts, primary keys, and selected foreign keys validated.")

if __name__=="__main__": main()
