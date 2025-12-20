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
clean_sales = pd.read_csv(PROC_DIR / "clean_sales.csv")
clean_orders = pd.read_csv(PROC_DIR / "clean_orders.csv")
clean_products = pd.read_csv(PROC_DIR / "clean_products.csv")
clean_customers = pd.read_csv(PROC_DIR / "clean_customers.csv")
clean_employees = pd.read_csv(PROC_DIR / "clean_employees.csv")
clean_suppliers = pd.read_csv(PROC_DIR / "clean_suppliers.csv")
best_sellers = pd.__file__


# Functions de calcul des KPI
def kpi_total_revenue(clean_sales):
    data_file = pd.DataFrame({
        "total_revenue": [clean_sales["line_total"].sum()]
    })

    data_file.to_csv(FINAL_DIR / "kpi_total_revenue.csv", index=False)


# Transform function for orders data
def kpi_revenue_by_product(clean_sales):
    # Standardize column names: lowercase + remove spaces
    clean_sales.columns = clean_sales.columns.str.strip().str.lower()
    
    # Check if the necessary columns exist
    if "product_id" not in clean_sales.columns or "line_total" not in clean_sales.columns:
        raise KeyError("Required columns 'product_id' or 'line_total' are missing in clean_sales")

    data_file = (
        clean_sales
        .groupby("product_id", as_index=False)["line_total"]
        .sum()
        .rename(columns={"line_total": "revenue"})
        .sort_values(by="revenue", ascending=False)
    )

    # Save the result
    data_file.to_csv(FINAL_DIR / "kpi_revenue_by_product.csv", index=False)



# Transform function for orders data
def kpi_revenue_by_employee(clean_sales, clean_orders):
    # Normalize column names: lowercase + strip spaces
    clean_sales.columns = clean_sales.columns.str.strip().str.lower()
    clean_orders.columns = clean_orders.columns.str.strip().str.lower()

    # Merge the data
    data_file = clean_sales.merge(
        clean_orders[["order_id", "employee_id"]],
        on="order_id",
        how="left"
    )

    # Group by employee and sum revenue
    result = (
        data_file.groupby("employee_id", as_index=False)["line_total"]
        .sum()
        .rename(columns={"line_total": "revenue"})
        .sort_values(by="revenue", ascending=False)
    )

    # Save to CSV
    result.to_csv(FINAL_DIR / "kpi_revenue_by_employee.csv", index=False)


# Transform function for orders data
def kpi_avg_delivery_time(clean_orders):
    data_file = pd.DataFrame({
        "delivery_time_days": [clean_orders["delivery_time_days"].mean()]
    })

    data_file.to_csv(FINAL_DIR / "kpi_avg_delivery_time.csv", index=False)


# Transform function for orders data
def kpi_sales_by_country(clean_sales, clean_orders):
    data_file = clean_sales.merge(
        clean_orders[["order_id", "ship_country"]],
        on="order_id",
        how="left"
    )

    result = (
        data_file.groupby("ship_country", as_index=False)["line_total"]
        .sum()
        .rename(columns={"line_total": "revenue"})
        .sort_values(by="revenue", ascending=False)
    )

    result.to_csv(FINAL_DIR / "kpi_sales_by_country.csv", index=False)


# Transform function for orders data
def kpi_best_selling_product(clean_sales):
    # Normalize column names
    clean_sales.columns = clean_sales.columns.str.strip().str.lower()

    # Group by product and sum quantities
    data_file = (
        clean_sales
        .groupby("product_id", as_index=False)["quantity"]
        .sum()
        .rename(columns={"quantity": "total_quantity_sold"})
        .sort_values(by="total_quantity_sold", ascending=False)
    )

    data_file.to_csv(FINAL_DIR / "kpi_best_selling_product.csv", index=False)



# Transform function for orders data
def kpi_employee_of_the_month(clean_sales, clean_orders):
    data_file = clean_sales.merge(
        clean_orders[["order_id", "employee_id"]],
        on="order_id",
        how="left"
    )

    result = (
        data_file.groupby("employee_id", as_index=False)["line_total"]
        .sum()
        .rename(columns={"line_total": "revenue"})
        .sort_values(by="revenue", ascending=False)
        .head(1)
    )

    result.to_csv(FINAL_DIR / "kpi_employee_of_the_month.csv", index=False)


# Transform function for orders data
def kpi_best_customer(clean_sales, clean_orders):
    df = clean_sales.merge(
        clean_orders[["order_id", "customer_id"]],
        on="order_id",
        how="left"
    )

    result = (
        df.groupby("customer_id", as_index=False)["line_total"]
        .sum()
        .rename(columns={"line_total": "revenue"})
        .sort_values(by="revenue", ascending=False)
        .head(1)
    )

    result.to_csv(FINAL_DIR / "kpi_best_customer.csv", index=False)


# Transform function for orders data
def kpi_customers_by_country(clean_sales, clean_orders, clean_customers):
    # Normalize column names
    clean_sales.columns = clean_sales.columns.str.strip().str.lower()
    clean_orders.columns = clean_orders.columns.str.strip().str.lower()
    clean_customers.columns = clean_customers.columns.str.strip().str.lower()

    # Ensure customer_id is string in all DataFrames
    clean_orders["customer_id"] = clean_orders["customer_id"].astype(str)
    clean_customers["customer_id"] = clean_customers["customer_id"].astype(str)

    # Merge sales with orders
    df = clean_sales.merge(
        clean_orders[["order_id", "customer_id"]],
        on="order_id",
        how="left"
    )

    # Merge with customers to get country
    df = df.merge(
        clean_customers[["customer_id", "country"]],
        on="customer_id",
        how="left"
    )

    # Group by country and sum revenue
    result = (
        df.groupby("country", as_index=False)["line_total"]
        .sum()
        .rename(columns={"line_total": "revenue"})
        .sort_values(by="revenue", ascending=False)
    )

    result.to_csv(FINAL_DIR / "kpi_customers_by_country.csv", index=False)



def kpi_most_profitable_product(clean_sales, clean_products):
    df = clean_sales.merge(
        clean_products[["product_id", "margin"]],
        left_on="product_id",
        right_on="product_id",
        how="left"
    )

    df["total_margin"] = df["margin"] * df["quantity"]

    result = (
        df.groupby("product_id", as_index=False)["total_margin"]
        .sum()
        .sort_values(by="total_margin", ascending=False)
        .head(1)
    )

    result.to_csv(FINAL_DIR / "kpi_most_profitable_product.csv", index=False)


def kpi_top_employees(clean_sales, clean_orders):
    df = clean_sales.merge(
        clean_orders[["order_id", "employee_id"]],
        on="order_id",
        how="left"
    )

    result = (
        df.groupby("employee_id", as_index=False)["line_total"]
        .sum()
        .rename(columns={"line_total": "revenue"})
        .sort_values(by="revenue", ascending=False)
        .head(5)
    )

    result.to_csv(FINAL_DIR / "kpi_top_5_employees.csv", index=False)


def kpi_employee_performance_by_country(clean_sales, clean_orders, clean_employees):
    # Normalize column names
    clean_sales.columns = clean_sales.columns.str.strip().str.lower()
    clean_orders.columns = clean_orders.columns.str.strip().str.lower()
    clean_employees.columns = clean_employees.columns.str.strip().str.lower()

    # Ensure employee_id is string in all DataFrames
    clean_orders["employee_id"] = clean_orders["employee_id"].astype(str)
    clean_employees["employee_id"] = clean_employees["employee_id"].astype(str)

    # Merge sales with orders
    df = clean_sales.merge(
        clean_orders[["order_id", "employee_id"]],
        on="order_id",
        how="left"
    )

    # Merge with employees to get country
    df = df.merge(
        clean_employees[["employee_id", "country"]],
        on="employee_id",
        how="left"
    )

    # Group by country and sum revenue
    result = (
        df.groupby("country", as_index=False)["line_total"]
        .sum()
        .rename(columns={"line_total": "revenue"})
        .sort_values(by="revenue", ascending=False)
    )

    result.to_csv(FINAL_DIR / "kpi_employee_performance_by_country.csv", index=False)
    return result


def kpi_revenue_by_category(clean_sales, clean_products):
    """
    KPI: Revenue per product category
    Includes product_id and product_name in the result.
    """

    # Normalize column names
    clean_sales.columns = clean_sales.columns.str.strip().str.lower()
    clean_products.columns = clean_products.columns.str.strip().str.lower()

    # Ensure product_id is string in both DataFrames
    clean_sales["product_id"] = clean_sales["product_id"].astype(str)
    clean_products["product_id"] = clean_products["product_id"].astype(str)

    # Merge sales with products to get product_id, product_name, and category
    df = clean_sales.merge(
        clean_products[["product_id", "product_name", "category"]],
        on="product_id",
        how="left"
    )


    if df.empty:
        return df

    # Group by category, product_id, and product_name to sum revenue
    result = (
        df.groupby(["category", "product_id", "product_name"], as_index=False)["line_total"]
        .sum()
        .rename(columns={"line_total": "revenue"})
        .sort_values(by=["category", "revenue"], ascending=[True, False])
    )

    # Save CSV
    result.to_csv(FINAL_DIR / "kpi_revenue_by_category.csv", index=False)
    return result




def kpi_best_seller_by_category(clean_sales, clean_products):
    # Normalize column names
    clean_sales.columns = clean_sales.columns.str.strip().str.lower()
    clean_products.columns = clean_products.columns.str.strip().str.lower()

    # Ensure product_id is string
    clean_sales["product_id"] = clean_sales["product_id"].astype(str)
    clean_products["product_id"] = clean_products["product_id"].astype(str)

    # Ensure quantity column exists and is numeric
    if "quantity" not in clean_sales.columns:
        raise KeyError("Column 'quantity' not found in clean_sales")
    clean_sales["quantity"] = pd.to_numeric(clean_sales["quantity"], errors='coerce')

    # Merge sales with products
    df = clean_sales.merge(
        clean_products[["product_id", "product_name", "category"]],
        on="product_id",
        how="left"
    )

    # Group by category, product_id, product_name
    grouped = df.groupby(["category", "product_id", "product_name"], as_index=False)["quantity"].sum()
    grouped.rename(columns={"quantity": "total_quantity_sold"}, inplace=True)

    # Get the best seller per category
    best_sellers = grouped.loc[grouped.groupby("category")["total_quantity_sold"].idxmax()]
    best_sellers = best_sellers.sort_values(by="category")

    # Save CSV only if there is data
    if not best_sellers.empty:
        best_sellers.to_csv(FINAL_DIR / "kpi_best_seller_by_category.csv", index=False)
        print("Best Seller by Category CSV generated successfully.")
    else:
        print("Best Seller by Category DataFrame is empty. CSV not created.")

    return best_sellers





def kpi_supplier_performance(clean_sales, clean_products, clean_suppliers):
    """
    KPI: Chiffre d'affaires par fournisseur
    """
    

    # Normalize column names
    clean_sales.columns = clean_sales.columns.str.strip().str.lower()
    clean_products.columns = clean_products.columns.str.strip().str.lower()
    clean_suppliers.columns = clean_suppliers.columns.str.strip().str.lower()

    # Ensure supplier_id is string in all DataFrames
    clean_products["supplier_id"] = clean_products["supplier_id"].astype(str)
    clean_suppliers["supplier_id"] = clean_suppliers["supplier_id"].astype(str)

    # Merge sales with products
    df = clean_sales.merge(
        clean_products[["product_id", "supplier_id"]],
        on="product_id",
        how="left"
    )

    # Merge with suppliers to get supplier name
    df = df.merge(
        clean_suppliers[["supplier_id", "supplier_name"]],
        on="supplier_id",
        how="left"
    )

    # Group by supplier and sum revenue
    result = (
        df.groupby("supplier_name", as_index=False)["line_total"]
        .sum()
        .rename(columns={
            "supplier_name": "supplier",
            "line_total": "revenue"
        })
        .sort_values(by="revenue", ascending=False)
    )

    # Save CSV
    result.to_csv(FINAL_DIR / "kpi_supplier_performance.csv", index=False)
    return result


def kpi_best_supplier(best_sellers, clean_products, clean_suppliers, clean_sales):
    """
    KPI : Best supplier based on all best-selling products (total revenue)
    
    Parameters:
        best_sellers: DataFrame avec ['product_id', 'product_name', 'category', 'total_quantity_sold']
        clean_products: DataFrame avec ['product_id', 'supplier_id', ...]
        clean_suppliers: DataFrame avec ['supplier_id', 'supplier_name', ...]
        clean_sales: DataFrame avec ['product_id', 'line_total', ...]
    """

    # Normalize column names
    clean_sales.columns = clean_sales.columns.str.strip().str.lower()

    # Group by product and sum quantities
    best_sellers = (
        clean_sales
        .groupby("product_id", as_index=False)["quantity"]
        .sum()
        .rename(columns={"quantity": "total_quantity_sold"})
        .sort_values(by="total_quantity_sold", ascending=False)
    )

    # Normaliser les colonnes
    best_sellers.columns = best_sellers.columns.str.strip().str.lower()
    clean_products.columns = clean_products.columns.str.strip().str.lower()
    clean_suppliers.columns = clean_suppliers.columns.str.strip().str.lower()
    clean_sales.columns = clean_sales.columns.str.strip().str.lower()

    # Convertir les IDs en string
    best_sellers["product_id"] = best_sellers["product_id"].astype(str)
    clean_products["product_id"] = clean_products["product_id"].astype(str)
    clean_products["supplier_id"] = clean_products["supplier_id"].astype(str)
    clean_suppliers["supplier_id"] = clean_suppliers["supplier_id"].astype(str)
    clean_sales["product_id"] = clean_sales["product_id"].astype(str)

    # Merge best_sellers avec clean_products pour récupérer supplier_id
    df = best_sellers.merge(
        clean_products[["product_id", "supplier_id"]],
        on="product_id",
        how="left"
    )

    # Merge avec clean_suppliers pour récupérer supplier_name
    df = df.merge(
        clean_suppliers[["supplier_id", "supplier_name"]],
        on="supplier_id",
        how="left"
    )

    # Merge avec clean_sales pour récupérer line_total
    df = df.merge(
        clean_sales[["product_id", "line_total"]],
        on="product_id",
        how="left"
    )

    # Calcul du KPI : chiffre d'affaires par fournisseur
    result = (
        df.groupby("supplier_name", as_index=False)["line_total"]
        .sum()
        .rename(columns={
            "supplier_name": "supplier",
            "line_total": "total_revenue_from_best_sellers"
        })
        .sort_values(by="total_revenue_from_best_sellers", ascending=False)
    )

    # Sauvegarde
    result.to_csv(FINAL_DIR / "kpi_best_supplier.csv", index=False)
    return result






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
    kpi_top_employees(clean_sales, clean_orders)
    kpi_employee_performance_by_country(clean_sales, clean_orders, clean_employees)
    kpi_revenue_by_category(clean_sales, clean_products)
    kpi_best_seller_by_category(clean_sales, clean_products)
    kpi_supplier_performance(clean_sales, clean_products, clean_suppliers)
    kpi_best_supplier(best_sellers, clean_products, clean_suppliers, clean_sales)


    print("✅ All KPI successfully generated")


