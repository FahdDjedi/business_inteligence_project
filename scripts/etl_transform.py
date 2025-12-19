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
customers = pd.read_csv(RAW_CSV_DIR / "Customers.csv")
orders = pd.read_csv(RAW_CSV_DIR / "Orders.csv")
order_details = pd.read_csv(RAW_CSV_DIR / "Order Details.csv")
products = pd.read_csv(RAW_CSV_DIR / "Products.csv")
employees = pd.read_csv(RAW_CSV_DIR / "Employees.csv")

# Functions de transformation des données
def transform_order_details(file = order_details):
    data_file = file

    # Garder uniquement les colonnes utiles
    data_file = data_file[[
        "Order ID",
        "Product",
        "Quantity",
        "Unit Price",
        "Discount",
        "Status ID",
        "Inventory ID"
    ]]

    # Nettoyage des prix
    data_file["Unit Price"] = (
        data_file["Unit Price"]
        .str.replace("€", "", regex=False)
        .astype(float)
    )

    # Nettoyage discount (0.00% -> 0.0)
    data_file["Discount"] = (
        data_file["Discount"]
        .str.replace("%", "", regex=False)
        .astype(float) / 100
    )

    # Calcul KPI clé
    data_file["line_total"] = data_file["Quantity"] * data_file["Unit Price"] * (1 - data_file["Discount"])

    return data_file


# Transform function for orders data
def transform_orders(file = orders):
    data_file = file

    data_file = data_file[[
        "Order ID",
        "Employee",
        "Customer",
        "Order Date",
        "Shipped Date",
        "Ship City",
        "Ship Country",
        "Shipping Fee",
        "Payment Type",
        "Status"
    ]]

    # Conversion dates
    data_file["Order Date"] = pd.to_datetime(data_file["Order Date"])
    data_file["Shipped Date"] = pd.to_datetime(data_file["Shipped Date"], errors="coerce")

    # Délai de livraison (KPI)
    data_file["delivery_time_days"] = (
        data_file["Shipped Date"] - data_file["Order Date"]
    ).dt.days

    return data_file


# Transform function for customers data
def transform_customers(file = customers):
    data_file = file 

    data_file = data_file[[
        "ID",
        "Company",
        "Job Title",
        "City",
        "State/Province",
        "Country/Region"
    ]]

    data_file = data_file.rename(columns={
        "ID": "customer_id",
        "Company": "customer_name"
    })

    # Normalisation Job Title
    data_file["Job Title"] = data_file["Job Title"].str.lower().str.strip()

    return data_file

# Transform function for products data
def transform_products(file = products):
    data_file = file

    data_file = data_file[[
        "Product Code",
        "Product Name",
        "Category",
        "Standard Cost",
        "List Price",
        "Reorder Level",
        "Target Level"
    ]]

    # Nettoyage prix
    data_file["Standard Cost"] = (
        data_file["Standard Cost"]
        .str.replace("€", "", regex=False)
        .astype(float)
    )

    data_file["List Price"] = (
        data_file["List Price"]
        .str.replace("€", "", regex=False)
        .astype(float)
    )

    # KPI marge
    data_file["margin"] = data_file["List Price"] - data_file["Standard Cost"]
    data_file["margin_rate"] = data_file["margin"] / data_file["List Price"]

    return data_file


# Transform function for employees data
def transform_employees(file = employees):
    data_file = file

    data_file = data_file[[
        "ID",
        "Company",
        "Job Title",
        "City",
        "State/Province",
        "Country/Region"
    ]]

    data_file = data_file.rename(columns={
        "ID": "employee_id"
    })

    data_file["Job Title"] = data_file["Job Title"].str.lower().str.strip()

    return data_file


if __name__ == "__main__":
    clean_sales = transform_order_details()
    clean_orders = transform_orders()
    clean_products = transform_products()
    clean_customers = transform_customers()
    clean_employees = transform_employees()

    clean_sales.to_csv(PROC_DIR / "clean_sales.csv", index=False)
    clean_orders.to_csv(PROC_DIR / "clean_orders.csv", index=False)
    clean_products.to_csv(PROC_DIR / "clean_products.csv", index=False)
    clean_customers.to_csv(PROC_DIR / "clean_customers.csv", index=False)
    clean_employees.to_csv(PROC_DIR / "clean_employees.csv", index=False)

    print("✅ ETL Transformation completed successfully")

