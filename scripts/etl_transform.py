import argparse
import os
from pathlib import Path
import pandas as pd
import sqlalchemy
from dotenv import load_dotenv, dotenv_values


# Racine du projet
BASE_DIR = Path(__file__).resolve().parent.parent
RAW_CSV_DIR = BASE_DIR / "data" / "raw" / "csv_files"

PROC_DIR = BASE_DIR / "data" / "processed"

# fichier important a uriliser 
customers = pd.read_csv(RAW_CSV_DIR / "customers.csv")
orders = pd.read_csv(RAW_CSV_DIR / "orders.csv")
order_details = pd.read_csv(RAW_CSV_DIR / "order details.csv")
products = pd.read_csv(RAW_CSV_DIR / "products.csv")
employees = pd.read_csv(RAW_CSV_DIR / "employees.csv")
suppliers = pd.read_csv(RAW_CSV_DIR / "suppliers.csv")

def transform_order_details(file=order_details):
    data_file = file[[
        "Order ID",
        "Product",
        "Quantity",
        "Unit Price",
        "Discount"
    ]].copy()

    data_file = data_file.rename(columns={
        "Order ID": "order_id",
        "Product": "product_id",
        "Unit Price": "unit_price"
    })

    data_file["unit_price"] = pd.to_numeric(
        data_file["unit_price"], errors="coerce"
    )

    data_file["Discount"] = (
        data_file["Discount"]
        .astype(str)
        .str.replace("%", "", regex=False)
    )
    data_file["Discount"] = pd.to_numeric(
        data_file["Discount"], errors="coerce"
    ) / 100

    data_file["line_total"] = (
        data_file["Quantity"] *
        data_file["unit_price"] *
        (1 - data_file["Discount"])
    )

    return data_file


def transform_orders(file=orders):

    col_map = {
        "Order ID": "order_id",
        "Employee": "employee_id",
        "Customer": "customer_id",
        "Order Date": "order_date",
        "Shipped Date": "shipped_date",
        "Ship Country/Region": "ship_country"
    }

    existing_cols = {k: v for k, v in col_map.items() if k in file.columns}

    data_file = file[list(existing_cols.keys())].copy()
    data_file = data_file.rename(columns=existing_cols)

    data_file["order_date"] = pd.to_datetime(data_file["order_date"])
    data_file["shipped_date"] = pd.to_datetime(
        data_file["shipped_date"], errors="coerce"
    )

    data_file["delivery_time_days"] = (
        data_file["shipped_date"] - data_file["order_date"]
    ).dt.days

    return data_file


def transform_customers(file=customers):
    data_file = file[[
        "ID",
        "Company",
        "City",
        "Country/Region"
    ]].copy()

    data_file = data_file.rename(columns={
        "ID": "customer_id",
        "Company": "customer_name",
        "Country/Region": "country"
    })

    return data_file


def transform_products(file=products):
    data_file = file[[
        "Supplier IDs",
        "Product Code",
        "Product Name",
        "Standard Cost",
        "List Price",
        "Category"
    ]].copy()

    data_file = data_file.rename(columns={
        "Supplier IDs": "supplier_id",
        "Product Code": "product_id",
        "Product Name": "product_name",
        "Standard Cost": "standard_cost",
        "List Price": "list_price",
        "Category": "category"
    })

    data_file["standard_cost"] = pd.to_numeric(
        data_file["standard_cost"], errors="coerce"
    )
    data_file["list_price"] = pd.to_numeric(
        data_file["list_price"], errors="coerce"
    )

    data_file["margin"] = data_file["list_price"] - data_file["standard_cost"]
    data_file["margin_rate"] = (
        data_file["margin"] / data_file["list_price"]
    )

    return data_file


def transform_employees(file=employees):
    data_file = file[[
        "ID",
        "Company",
        "Country/Region"
    ]].copy()

    data_file = data_file.rename(columns={
        "ID": "employee_id",
        "Company": "employee_name",
        "Country/Region": "country"
    })

    return data_file


def transform_suppliers(file=suppliers):
    data_file = file[[
        "ID",
        "Company",
        "Country/Region"
    ]].copy()

    data_file = data_file.rename(columns={
        "ID": "supplier_id",
        "Company": "supplier_name",
        "Country/Region": "country"
    })

    return data_file


if __name__ == "__main__":
    clean_sales = transform_order_details()
    clean_orders = transform_orders()
    clean_products = transform_products()
    clean_customers = transform_customers()
    clean_employees = transform_employees()
    clean_suppliers = transform_suppliers()

    clean_sales.to_csv(PROC_DIR / "clean_sales.csv", index=False)
    clean_orders.to_csv(PROC_DIR / "clean_orders.csv", index=False)
    clean_products.to_csv(PROC_DIR / "clean_products.csv", index=False)
    clean_customers.to_csv(PROC_DIR / "clean_customers.csv", index=False)
    clean_employees.to_csv(PROC_DIR / "clean_employees.csv", index=False)
    clean_suppliers.to_csv(PROC_DIR / "clean_suppliers.csv", index=False)

    print("✅ ETL Transformation completed successfully")

