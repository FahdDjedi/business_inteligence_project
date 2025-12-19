import argparse
import os
from pathlib import Path
import pandas as pd
import sqlalchemy
from dotenv import load_dotenv, dotenv_values
import matplotlib.pyplot as plt

BASE_DIR = Path(__file__).resolve().parent
FINAL_DIR = BASE_DIR / "data" / "final"
FIGURES_DIR = BASE_DIR / "figures"

FIGURES_DIR.mkdir(parents=True, exist_ok=True)

def save_plot(fig_name):
    plt.tight_layout()
    plt.savefig(FIGURES_DIR / fig_name)
    plt.close()


def plot_total_revenue():
    df = pd.read_csv(FINAL_DIR / "kpi_total_revenue.csv")

    plt.figure()
    plt.bar(["Total Revenue"], df["total_revenue"])
    plt.title("Total Revenue")
    plt.ylabel("Revenue")

    save_plot("total_revenue.png")


def plot_revenue_by_product():
    df = pd.read_csv(FINAL_DIR / "kpi_revenue_by_product.csv").head(10)

    plt.figure(figsize=(10, 5))
    plt.bar(df["Product"], df["revenue"])
    plt.title("Top 10 Products by Revenue")
    plt.xlabel("Product")
    plt.ylabel("Revenue")
    plt.xticks(rotation=45, ha="right")

    save_plot("revenue_by_product.png")



def plot_best_selling_product():
    df = pd.read_csv(FINAL_DIR / "kpi_best_selling_product.csv").head(5)

    plt.figure()
    plt.bar(df["Product"], df["total_quantity_sold"])
    plt.title("Best Selling Products")
    plt.ylabel("Quantity Sold")

    save_plot("best_selling_product.png")


def plot_sales_by_country():
    df = pd.read_csv(FINAL_DIR / "kpi_sales_by_country.csv").head(10)

    plt.figure(figsize=(10, 5))
    plt.bar(df["Ship Country"], df["revenue"])
    plt.title("Sales by Country")
    plt.xlabel("Country")
    plt.ylabel("Revenue")
    plt.xticks(rotation=45, ha="right")

    save_plot("sales_by_country.png")


def plot_revenue_by_employee():
    df = pd.read_csv(FINAL_DIR / "kpi_revenue_by_employee.csv").head(10)

    plt.figure(figsize=(10, 5))
    plt.bar(df["Employee"], df["revenue"])
    plt.title("Top 10 Employees by Revenue")
    plt.xlabel("Employee")
    plt.ylabel("Revenue")
    plt.xticks(rotation=45, ha="right")

    save_plot("revenue_by_employee.png")


def plot_employee_of_the_month():
    df = pd.read_csv(FINAL_DIR / "kpi_employee_of_the_month.csv")

    plt.figure()
    plt.bar(df["Employee"], df["revenue"])
    plt.title("Employee of the Month")
    plt.ylabel("Revenue")

    save_plot("employee_of_the_month.png")


def plot_best_customer():
    df = pd.read_csv(FINAL_DIR / "kpi_best_customer.csv")

    plt.figure()
    plt.bar(df["Customer"], df["revenue"])
    plt.title("Best Customer")
    plt.ylabel("Revenue")

    save_plot("best_customer.png")


def plot_revenue_by_category():
    df = pd.read_csv(FINAL_DIR / "kpi_revenue_by_category.csv")

    plt.figure()
    plt.bar(df["Category"], df["revenue"])
    plt.title("Revenue by Product Category")
    plt.xlabel("Category")
    plt.ylabel("Revenue")
    plt.xticks(rotation=45, ha="right")

    save_plot("revenue_by_category.png")


if __name__ == "__main__":

    plot_total_revenue()
    plot_revenue_by_product()
    plot_best_selling_product()
    plot_sales_by_country()
    plot_revenue_by_employee()
    plot_employee_of_the_month()
    plot_best_customer()
    plot_revenue_by_category()

    print("✅ KPI analysis & figures generated successfully")
