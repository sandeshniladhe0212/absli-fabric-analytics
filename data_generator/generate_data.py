#!/usr/bin/env python3
"""Generate exactly 1,000,000 deterministic synthetic enterprise rows.

Uses only Python standard-library modules and writes CSV files in chunks.
Run from repository root:
  python data_generator/generate_data.py --output data/generated --seed 42
"""
from __future__ import annotations
import argparse
import csv
import json
import random
from datetime import date, timedelta
from pathlib import Path

COUNTS = {
    "dim_customer": 10_000,
    "dim_product": 2_000,
    "dim_supplier": 500,
    "dim_employee": 200,
    "dim_warehouse": 20,
    "dim_department": 12,
    "dim_date": 1_096,
    "fact_sales": 500_000,
    "fact_purchase": 100_000,
    "fact_inventory_snapshot": 150_000,
    "fact_payment": 100_000,
    "fact_shipment": 50_000,
    "fact_finance_transaction": 86_172,
}
TOTAL_ROWS = sum(COUNTS.values())
START_DATE = date(2024, 1, 1)
CITIES = [
    ("Mumbai", "Maharashtra"), ("Pune", "Maharashtra"),
    ("Nashik", "Maharashtra"), ("Bengaluru", "Karnataka"),
    ("Chennai", "Tamil Nadu"), ("Hyderabad", "Telangana"),
    ("Delhi", "Delhi"), ("Jaipur", "Rajasthan"),
    ("Ahmedabad", "Gujarat"), ("Kochi", "Kerala"),
    ("Indore", "Madhya Pradesh"), ("Kolkata", "West Bengal"),
]
DEPARTMENTS = [
    "Sales", "Procurement", "Inventory", "Finance", "Supply Chain",
    "Human Resources", "Information Technology", "Marketing",
    "Customer Service", "Operations", "Legal", "Administration",
]
PRODUCT_CATEGORIES = {
    "Electronics": ["Accessories", "Computers", "Audio"],
    "Grocery": ["Staples", "Beverages", "Packaged Food"],
    "Apparel": ["Men", "Women", "Kids"],
    "Home": ["Kitchen", "Furniture", "Decor"],
    "Personal Care": ["Skin Care", "Hair Care", "Hygiene"],
}
FIRST_NAMES = ["Aarav", "Vivaan", "Aditya", "Vihaan", "Arjun", "Sai", "Anaya", "Diya", "Aadhya", "Ira", "Riya", "Mira"]
LAST_NAMES = ["Sharma", "Patel", "Desai", "Iyer", "Reddy", "Mehta", "Nair", "Kulkarni", "Singh", "Joshi"]
COMPANY_WORDS = ["Apex", "Pioneer", "BluePeak", "Evergreen", "Summit", "Vertex", "Crest", "Nova", "Prime", "Horizon"]

def date_key(d: date) -> int:
    return d.year * 10000 + d.month * 100 + d.day

def write_csv(path: Path, header: list[str], rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    count = 0
    with path.open("w", newline="", encoding="utf-8-sig") as f:
        writer = csv.writer(f)
        writer.writerow(header)
        for row in rows:
            writer.writerow(row)
            count += 1
    return count

def batched_rows(count, factory, batch_size=10_000):
    # Factory receives a zero-based row index.
    for start in range(0, count, batch_size):
        for i in range(start, min(start + batch_size, count)):
            yield factory(i)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", default="data/generated")
    parser.add_argument("--seed", type=int, default=42)
    args = parser.parse_args()
    rng = random.Random(args.seed)
    out = Path(args.output)
    out.mkdir(parents=True, exist_ok=True)
    manifest = {"project": "absli-fabric-analytics", "seed": args.seed,
                "target_total_rows": TOTAL_ROWS, "tables": {}}

    def record(name, header, rows):
        n = write_csv(out / f"{name}.csv", header, rows)
        manifest["tables"][name] = {"rows": n, "file": f"{name}.csv"}
        print(f"{name}: {n:,} rows")

    record("dim_department",
        ["department_id","department_name","cost_center"],
        ([i+1, name, f"CC-{1000+i}"] for i,name in enumerate(DEPARTMENTS)))

    record("dim_customer",
        ["customer_id","customer_name","customer_segment","city","state","signup_date","is_active"],
        ([i+1, f"{FIRST_NAMES[i % len(FIRST_NAMES)]} {LAST_NAMES[(i*7) % len(LAST_NAMES)]} Customer {i+1:05d}",
          ["Retail","SMB","Enterprise","Wholesale"][i % 4],
          CITIES[i % len(CITIES)][0], CITIES[i % len(CITIES)][1],
          (START_DATE + timedelta(days=rng.randint(0, 1095))).isoformat(),
          1 if i % 17 else 0] for i in range(COUNTS["dim_customer"])))

    def product_rows():
        for i in range(COUNTS["dim_product"]):
            category = list(PRODUCT_CATEGORIES)[i % len(PRODUCT_CATEGORIES)]
            sub = PRODUCT_CATEGORIES[category][(i // len(PRODUCT_CATEGORIES)) % 3]
            cost = round(rng.uniform(50, 15000), 2)
            price = round(cost * rng.uniform(1.12, 1.65), 2)
            yield [i+1, f"{category} Product {i+1:04d}", category, sub, cost, price, 1 if i % 23 else 0]
    record("dim_product", ["product_id","product_name","category","subcategory","standard_cost","list_price","is_active"], product_rows())

    record("dim_supplier",
        ["supplier_id","supplier_name","supplier_category","city","state","rating"],
        ([i+1, f"{COMPANY_WORDS[i % len(COMPANY_WORDS)]} Suppliers Pvt Ltd {i+1:03d}",
          ["Domestic","International","Regional"][i % 3],
          CITIES[i % len(CITIES)][0], CITIES[i % len(CITIES)][1],
          round(rng.uniform(2.5,5.0),1)] for i in range(COUNTS["dim_supplier"])))

    record("dim_employee",
        ["employee_id","employee_name","department_id","job_title","hire_date","employment_status"],
        ([i+1, f"{FIRST_NAMES[i % len(FIRST_NAMES)]} {LAST_NAMES[(i*3) % len(LAST_NAMES)]} Employee {i+1:03d}",
          (i % len(DEPARTMENTS))+1, ["Executive","Manager","Analyst","Associate","Specialist"][i % 5],
          (START_DATE - timedelta(days=rng.randint(30,2500))).isoformat(),
          "Active" if i % 19 else "Inactive"] for i in range(COUNTS["dim_employee"])))

    record("dim_warehouse",
        ["warehouse_id","warehouse_name","city","state","capacity_units"],
        ([i+1, f"WH-{i+1:03d}", CITIES[i % len(CITIES)][0], CITIES[i % len(CITIES)][1],
          rng.randint(20000,200000)] for i in range(COUNTS["dim_warehouse"])))

    def date_rows():
        for i in range(COUNTS["dim_date"]):
            d = START_DATE + timedelta(days=i)
            yield [date_key(d), d.isoformat(), d.year, (d.month-1)//3+1, d.month,
                   d.strftime("%B"), d.day, d.strftime("%A")]
    record("dim_date", ["date_key","calendar_date","year","quarter","month","month_name","day_of_month","day_of_week"], date_rows())

    def sales_rows():
        for i in range(COUNTS["fact_sales"]):
            qty = rng.randint(1,12)
            unit = round(rng.uniform(100,12000),2)
            gross = qty * unit
            discount = round(gross * rng.uniform(0,0.15),2)
            tax = round((gross-discount)*0.05,2)
            net = round(gross-discount+tax,2)
            d = START_DATE + timedelta(days=rng.randint(0,1095))
            yield [i+1,date_key(d),rng.randint(1,10000),rng.randint(1,2000),
                   rng.randint(1,200),rng.randint(1,20),qty,unit,discount,tax,net,
                   ["Completed","Completed","Completed","Pending","Cancelled"][i % 5]]
    record("fact_sales",
        ["sale_id","date_key","customer_id","product_id","employee_id","warehouse_id",
         "quantity","unit_price","discount_amount","tax_amount","net_amount","sale_status"],
        sales_rows())

    def purchase_rows():
        for i in range(COUNTS["fact_purchase"]):
            qty = rng.randint(5,500)
            cost = round(rng.uniform(40,10000),2)
            d = START_DATE + timedelta(days=rng.randint(0,1095))
            yield [i+1,date_key(d),rng.randint(1,500),rng.randint(1,2000),
                   rng.randint(1,200),rng.randint(1,20),qty,cost,round(qty*cost,2),
                   ["Received","Received","Open","Partially Received"][i % 4]]
    record("fact_purchase",
        ["purchase_id","date_key","supplier_id","product_id","employee_id","warehouse_id",
         "quantity","unit_cost","total_cost","purchase_status"], purchase_rows())

    def inventory_rows():
        for i in range(COUNTS["fact_inventory_snapshot"]):
            opening = rng.randint(0,5000)
            received = rng.randint(0,1500)
            sold = rng.randint(0,1200)
            closing = max(0, opening + received - sold)
            d = START_DATE + timedelta(days=rng.randint(0,1095))
            yield [i+1,date_key(d),rng.randint(1,2000),rng.randint(1,20),
                   opening,received,sold,closing,rng.randint(100,800)]
    record("fact_inventory_snapshot",
        ["snapshot_id","date_key","product_id","warehouse_id","opening_qty",
         "received_qty","sold_qty","closing_qty","reorder_level"], inventory_rows())

    def payment_rows():
        for i in range(COUNTS["fact_payment"]):
            d = START_DATE + timedelta(days=rng.randint(0,1095))
            yield [i+1, i+1, date_key(d), round(rng.uniform(100,50000),2),
                   ["UPI","Card","Bank Transfer","Cash"][i % 4],
                   ["Successful","Successful","Pending","Failed"][i % 4]]
    record("fact_payment",
        ["payment_id","sale_id","payment_date_key","amount","payment_method","payment_status"], payment_rows())

    def shipment_rows():
        for i in range(COUNTS["fact_shipment"]):
            d = START_DATE + timedelta(days=rng.randint(0,1095))
            yield [i+1,i+1,date_key(d),rng.randint(1,20),
                   ["BlueDart","Delhivery","DTDC","In-house"][i % 4],
                   rng.randint(1,12),["Delivered","Delivered","In Transit","Delayed"][i % 4]]
    record("fact_shipment",
        ["shipment_id","sale_id","date_key","warehouse_id","carrier","shipped_qty","delivery_status"], shipment_rows())

    def finance_rows():
        domains = ["Sales","Procurement","Inventory","HR","Operations"]
        for i in range(COUNTS["fact_finance_transaction"]):
            d = START_DATE + timedelta(days=rng.randint(0,1095))
            amount = round(rng.uniform(500,250000),2)
            debit = amount if i % 2 == 0 else 0.0
            credit = amount if i % 2 else 0.0
            domain = domains[i % len(domains)]
            ref_id = (i % 500000)+1 if domain == "Sales" else (i % 100000)+1
            yield [i+1,date_key(d),(i % 12)+1,rng.randint(1,200),
                   ["Operating Expense","Revenue","Asset Purchase","Payroll"][i % 4],
                   f"GL-{4000+(i%30)}",domain,ref_id,debit,credit,
                   f"Synthetic {domain.lower()} finance posting {i+1}"]
    record("fact_finance_transaction",
        ["finance_transaction_id","date_key","department_id","employee_id","transaction_type",
         "account_code","reference_domain","reference_id","debit_amount","credit_amount","description"],
        finance_rows())

    actual = sum(x["rows"] for x in manifest["tables"].values())
    manifest["actual_total_rows"] = actual
    manifest["total_matches_target"] = actual == TOTAL_ROWS
    (out / "generation_manifest.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    if actual != TOTAL_ROWS:
        raise SystemExit(f"Expected {TOTAL_ROWS:,} rows but generated {actual:,}")
    print(f"\nSUCCESS: generated exactly {actual:,} rows in {out.resolve()}")

if __name__ == "__main__":
    main()
