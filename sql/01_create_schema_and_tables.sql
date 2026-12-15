-- SQL Server / Azure SQL staging model.
-- Run this script in a dedicated development database.
IF NOT EXISTS (SELECT 1 FROM sys.schemas WHERE name = 'absli')
    EXEC('CREATE SCHEMA absli');
GO

CREATE TABLE absli.dim_department (
 department_id INT NOT NULL PRIMARY KEY, department_name NVARCHAR(100) NOT NULL,
 cost_center NVARCHAR(20) NOT NULL
);
CREATE TABLE absli.dim_customer (
 customer_id INT NOT NULL PRIMARY KEY, customer_name NVARCHAR(150) NOT NULL,
 customer_segment NVARCHAR(30) NOT NULL, city NVARCHAR(80), state NVARCHAR(80),
 signup_date DATE, is_active BIT NOT NULL
);
CREATE TABLE absli.dim_product (
 product_id INT NOT NULL PRIMARY KEY, product_name NVARCHAR(150) NOT NULL,
 category NVARCHAR(80), subcategory NVARCHAR(80), standard_cost DECIMAL(18,2),
 list_price DECIMAL(18,2), is_active BIT NOT NULL
);
CREATE TABLE absli.dim_supplier (
 supplier_id INT NOT NULL PRIMARY KEY, supplier_name NVARCHAR(150) NOT NULL,
 supplier_category NVARCHAR(40), city NVARCHAR(80), state NVARCHAR(80), rating DECIMAL(3,1)
);
CREATE TABLE absli.dim_employee (
 employee_id INT NOT NULL PRIMARY KEY, employee_name NVARCHAR(150) NOT NULL,
 department_id INT NOT NULL, job_title NVARCHAR(80), hire_date DATE,
 employment_status NVARCHAR(30),
 CONSTRAINT FK_employee_department FOREIGN KEY (department_id) REFERENCES absli.dim_department(department_id)
);
CREATE TABLE absli.dim_warehouse (
 warehouse_id INT NOT NULL PRIMARY KEY, warehouse_name NVARCHAR(80) NOT NULL,
 city NVARCHAR(80), state NVARCHAR(80), capacity_units INT
);
CREATE TABLE absli.dim_date (
 date_key INT NOT NULL PRIMARY KEY, calendar_date DATE NOT NULL,
 [year] SMALLINT, [quarter] TINYINT, [month] TINYINT,
 month_name NVARCHAR(20), day_of_month TINYINT, day_of_week NVARCHAR(20)
);

CREATE TABLE absli.fact_sales (
 sale_id BIGINT NOT NULL PRIMARY KEY, date_key INT NOT NULL, customer_id INT NOT NULL,
 product_id INT NOT NULL, employee_id INT NOT NULL, warehouse_id INT NOT NULL,
 quantity INT NOT NULL, unit_price DECIMAL(18,2), discount_amount DECIMAL(18,2),
 tax_amount DECIMAL(18,2), net_amount DECIMAL(18,2), sale_status NVARCHAR(30),
 CONSTRAINT FK_sales_date FOREIGN KEY(date_key) REFERENCES absli.dim_date(date_key),
 CONSTRAINT FK_sales_customer FOREIGN KEY(customer_id) REFERENCES absli.dim_customer(customer_id),
 CONSTRAINT FK_sales_product FOREIGN KEY(product_id) REFERENCES absli.dim_product(product_id),
 CONSTRAINT FK_sales_employee FOREIGN KEY(employee_id) REFERENCES absli.dim_employee(employee_id),
 CONSTRAINT FK_sales_warehouse FOREIGN KEY(warehouse_id) REFERENCES absli.dim_warehouse(warehouse_id)
);
CREATE TABLE absli.fact_purchase (
 purchase_id BIGINT NOT NULL PRIMARY KEY, date_key INT NOT NULL, supplier_id INT NOT NULL,
 product_id INT NOT NULL, employee_id INT NOT NULL, warehouse_id INT NOT NULL,
 quantity INT NOT NULL, unit_cost DECIMAL(18,2), total_cost DECIMAL(18,2), purchase_status NVARCHAR(30),
 CONSTRAINT FK_purchase_date FOREIGN KEY(date_key) REFERENCES absli.dim_date(date_key),
 CONSTRAINT FK_purchase_supplier FOREIGN KEY(supplier_id) REFERENCES absli.dim_supplier(supplier_id),
 CONSTRAINT FK_purchase_product FOREIGN KEY(product_id) REFERENCES absli.dim_product(product_id),
 CONSTRAINT FK_purchase_employee FOREIGN KEY(employee_id) REFERENCES absli.dim_employee(employee_id),
 CONSTRAINT FK_purchase_warehouse FOREIGN KEY(warehouse_id) REFERENCES absli.dim_warehouse(warehouse_id)
);
CREATE TABLE absli.fact_inventory_snapshot (
 snapshot_id BIGINT NOT NULL PRIMARY KEY, date_key INT NOT NULL, product_id INT NOT NULL,
 warehouse_id INT NOT NULL, opening_qty INT, received_qty INT, sold_qty INT,
 closing_qty INT, reorder_level INT,
 CONSTRAINT FK_inventory_date FOREIGN KEY(date_key) REFERENCES absli.dim_date(date_key),
 CONSTRAINT FK_inventory_product FOREIGN KEY(product_id) REFERENCES absli.dim_product(product_id),
 CONSTRAINT FK_inventory_warehouse FOREIGN KEY(warehouse_id) REFERENCES absli.dim_warehouse(warehouse_id)
);
CREATE TABLE absli.fact_payment (
 payment_id BIGINT NOT NULL PRIMARY KEY, sale_id BIGINT NOT NULL, payment_date_key INT NOT NULL,
 amount DECIMAL(18,2), payment_method NVARCHAR(40), payment_status NVARCHAR(30),
 CONSTRAINT FK_payment_sale FOREIGN KEY(sale_id) REFERENCES absli.fact_sales(sale_id),
 CONSTRAINT FK_payment_date FOREIGN KEY(payment_date_key) REFERENCES absli.dim_date(date_key)
);
CREATE TABLE absli.fact_shipment (
 shipment_id BIGINT NOT NULL PRIMARY KEY, sale_id BIGINT NOT NULL, date_key INT NOT NULL,
 warehouse_id INT NOT NULL, carrier NVARCHAR(60), shipped_qty INT, delivery_status NVARCHAR(30),
 CONSTRAINT FK_shipment_sale FOREIGN KEY(sale_id) REFERENCES absli.fact_sales(sale_id),
 CONSTRAINT FK_shipment_date FOREIGN KEY(date_key) REFERENCES absli.dim_date(date_key),
 CONSTRAINT FK_shipment_warehouse FOREIGN KEY(warehouse_id) REFERENCES absli.dim_warehouse(warehouse_id)
);
CREATE TABLE absli.fact_finance_transaction (
 finance_transaction_id BIGINT NOT NULL PRIMARY KEY, date_key INT NOT NULL, department_id INT NOT NULL,
 employee_id INT NOT NULL, transaction_type NVARCHAR(50), account_code NVARCHAR(20),
 reference_domain NVARCHAR(40), reference_id BIGINT, debit_amount DECIMAL(18,2),
 credit_amount DECIMAL(18,2), description NVARCHAR(200),
 CONSTRAINT FK_finance_date FOREIGN KEY(date_key) REFERENCES absli.dim_date(date_key),
 CONSTRAINT FK_finance_department FOREIGN KEY(department_id) REFERENCES absli.dim_department(department_id),
 CONSTRAINT FK_finance_employee FOREIGN KEY(employee_id) REFERENCES absli.dim_employee(employee_id)
);
GO
