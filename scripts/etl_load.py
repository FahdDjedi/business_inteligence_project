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

FINAL_DIR = BASE_DIR / "data" / "final"

# Chargement des fichiers transformés
clean_sales = pd.read_csv(PROC_DIR / "clean_sales.csv", index=False)
clean_orders = pd.read_csv(PROC_DIR / "clean_orders.csv", index=False)
clean_products = pd.read_csv(PROC_DIR / "clean_products.csv", index=False)
clean_customers = pd.read_csv(PROC_DIR / "clean_customers.csv", index=False)
clean_employees = pd.read_csv(PROC_DIR / "clean_employees.csv", index=False)


# Functions de calcul des KPI
def kpi_total_revenue(clean_sales):
    data_file = pd.DataFrame({
        "total_revenue": [clean_sales["line_total"].sum()]
    })

    data_file.to_csv(FINAL_DIR / "kpi_total_revenue.csv", index=False)


# Transform function for orders data
def kpi_revenue_by_product(clean_sales):
    data_file = (
        clean_sales
        .groupby("Product", as_index=False)["line_total"]
        .sum()
        .rename(columns={"line_total": "revenue"})
        .sort_values(by="revenue", ascending=False)
    )

    data_file.to_csv(FINAL_DIR / "kpi_revenue_by_product.csv", index=False)


# Transform function for orders data
def kpi_revenue_by_employee(clean_sales, clean_orders):
    data_file = clean_sales.merge(
        clean_orders[["Order ID", "Employee"]],
        on="Order ID",
        how="left"
    )

    result = (
        data_file.groupby("Employee", as_index=False)["line_total"]
        .sum()
        .rename(columns={"line_total": "revenue"})
        .sort_values(by="revenue", ascending=False)
    )

    result.to_csv(FINAL_DIR / "kpi_revenue_by_employee.csv", index=False)


# Transform function for orders data
def kpi_avg_delivery_time(clean_orders):
    data_file = pd.DataFrame({
        "avg_delivery_time_days": [clean_orders["delivery_time_days"].mean()]
    })

    data_file.to_csv(FINAL_DIR / "kpi_avg_delivery_time.csv", index=False)


# Transform function for orders data
def kpi_sales_by_country(clean_sales, clean_orders):
    data_file = clean_sales.merge(
        clean_orders[["Order ID", "Ship Country"]],
        on="Order ID",
        how="left"
    )

    result = (
        data_file.groupby("Ship Country", as_index=False)["line_total"]
        .sum()
        .rename(columns={"line_total": "revenue"})
        .sort_values(by="revenue", ascending=False)
    )

    result.to_csv(FINAL_DIR / "kpi_sales_by_country.csv", index=False)


# Transform function for orders data
def kpi_best_selling_product(clean_sales):
    data_file = (
        clean_sales
        .groupby("Product", as_index=False)["Quantity"]
        .sum()
        .rename(columns={"Quantity": "total_quantity_sold"})
        .sort_values(by="total_quantity_sold", ascending=False)
    )

    data_file.to_csv(FINAL_DIR / "kpi_best_selling_product.csv", index=False)


# Transform function for orders data
def kpi_employee_of_the_month(clean_sales, clean_orders):
    data_file = clean_sales.merge(
        clean_orders[["Order ID", "Employee"]],
        on="Order ID",
        how="left"
    )

    result = (
        data_file.groupby("Employee", as_index=False)["line_total"]
        .sum()
        .rename(columns={"line_total": "revenue"})
        .sort_values(by="revenue", ascending=False)
        .head(1)
    )

    result.to_csv(FINAL_DIR / "kpi_employee_of_the_month.csv", index=False)


# Transform function for orders data
def kpi_best_customer(clean_sales, clean_orders):
    df = clean_sales.merge(
        clean_orders[["Order ID", "Customer"]],
        on="Order ID",
        how="left"
    )

    result = (
        df.groupby("Customer", as_index=False)["line_total"]
        .sum()
        .rename(columns={"line_total": "revenue"})
        .sort_values(by="revenue", ascending=False)
        .head(1)
    )

    result.to_csv(FINAL_DIR / "kpi_best_customer.csv", index=False)


# Transform function for orders data
def kpi_customers_by_country(clean_sales, clean_orders, clean_customers):
    df = clean_sales.merge(
        clean_orders[["Order ID", "Customer"]],
        on="Order ID",
        how="left"
    )

    df = df.merge(
        clean_customers[["customer_id", "Country/Region"]],
        left_on="Customer",
        right_on="customer_id",
        how="left"
    )

    result = (
        df.groupby("Country/Region", as_index=False)["line_total"]
        .sum()
        .rename(columns={"line_total": "revenue"})
        .sort_values(by="revenue", ascending=False)
    )

    result.to_csv(FINAL_DIR / "kpi_customers_by_country.csv", index=False)


def kpi_most_profitable_product(clean_sales, clean_products):
    df = clean_sales.merge(
        clean_products[["Product Code", "margin"]],
        left_on="Product",
        right_on="Product Code",
        how="left"
    )

    df["total_margin"] = df["margin"] * df["Quantity"]

    result = (
        df.groupby("Product", as_index=False)["total_margin"]
        .sum()
        .sort_values(by="total_margin", ascending=False)
        .head(1)
    )

    result.to_csv(FINAL_DIR / "kpi_most_profitable_product.csv", index=False)


def kpi_revenue_by_category(clean_sales, clean_products):
    df = clean_sales.merge(
        clean_products[["Product Code", "Category"]],
        left_on="Product",
        right_on="Product Code",
        how="left"
    )

    result = (
        df.groupby("Category", as_index=False)["line_total"]
        .sum()
        .rename(columns={"line_total": "revenue"})
        .sort_values(by="revenue", ascending=False)
    )

    result.to_csv(FINAL_DIR / "kpi_revenue_by_category.csv", index=False)


def kpi_top_employees(clean_sales, clean_orders):
    df = clean_sales.merge(
        clean_orders[["Order ID", "Employee"]],
        on="Order ID",
        how="left"
    )

    result = (
        df.groupby("Employee", as_index=False)["line_total"]
        .sum()
        .rename(columns={"line_total": "revenue"})
        .sort_values(by="revenue", ascending=False)
        .head(5)
    )

    result.to_csv(FINAL_DIR / "kpi_top_5_employees.csv", index=False)


def kpi_employee_performance_by_country(clean_sales, clean_orders, clean_employees):
    df = clean_sales.merge(
        clean_orders[["Order ID", "Employee"]],
        on="Order ID",
        how="left"
    )

    df = df.merge(
        clean_employees[["employee_id", "Country/Region"]],
        left_on="Employee",
        right_on="employee_id",
        how="left"
    )

    result = (
        df.groupby("Country/Region", as_index=False)["line_total"]
        .sum()
        .rename(columns={"line_total": "revenue"})
        .sort_values(by="revenue", ascending=False)
    )

    result.to_csv(FINAL_DIR / "kpi_employee_performance_by_country.csv", index=False)



if __name__ == "__main__":

    kpi_total_revenue(clean_sales)
    kpi_revenue_by_product(clean_sales)
    kpi_revenue_by_employee(clean_sales, clean_orders)
    kpi_best_selling_product(clean_sales)
    kpi_sales_by_country(clean_sales, clean_orders)
    kpi_employee_of_the_month(clean_sales, clean_orders)
    kpi_best_customer(clean_sales, clean_orders)
    kpi_customers_by_country(clean_sales, clean_orders, clean_customers)
    kpi_most_profitable_product(clean_sales, clean_products)
    kpi_revenue_by_category(clean_sales, clean_products)
    kpi_top_employees(clean_sales, clean_orders)
    kpi_employee_performance_by_country(clean_sales, clean_orders, clean_employees)

    print("✅ All KPI successfully generated")


