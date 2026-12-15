# Business Requirements – ABSLI Fabric Analytics

## Business objective
Build a learning-grade enterprise analytics platform that integrates six business domains and supports consistent reporting in Microsoft Fabric and Power BI.

## Scope
1. Sales: analyze sales value, units, customer activity, product performance, and sales status.
2. Procurement: analyze purchase value, supplier activity, and purchasing volume.
3. Inventory: analyze stock position by product, warehouse, and snapshot date.
4. Finance: analyze illustrative debit/credit activity, expense categories, and finance transaction value.
5. Supply Chain: analyze shipments, delivery status, and shipped quantities.
6. HR: provide employee and department reference data for organizational analysis.

## Users
- Executive leadership: consolidated performance and trends.
- Sales managers: sales and customer performance.
- Procurement managers: supplier and purchase performance.
- Inventory managers: stock availability and replenishment.
- Finance teams: transaction and expense analysis.
- Supply-chain teams: shipment and delivery performance.
- HR teams: workforce distribution.

## Key business questions
- What is net sales value by month, product, customer, and warehouse?
- Which products and customers contribute most to sales?
- What is the purchase value by supplier and month?
- Which products have low closing stock relative to reorder level?
- What proportion of shipments are delivered?
- How do finance transactions vary by department and transaction type?
- How many employees are assigned to each department?

## Assumptions
- All generated data is synthetic.
- Currency is INR.
- Dates span 2024-01-01 through 2026-12-31.
- The dataset is designed for engineering and analytics practice, not for statutory accounting or operational decision-making.
- The starter model is intentionally simplified; production modeling would require source-system profiling, business-owner sign-off, and detailed accounting/inventory rules.

## Out of scope
- Real customer/employee personal information.
- Actual banking/payment credentials.
- Statutory tax computation.
- A fully balanced general ledger.
- Real-time source connectivity.
