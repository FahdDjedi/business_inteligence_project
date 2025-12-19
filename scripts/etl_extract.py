import argparse
import os
from pathlib import Path
import pandas as pd
import sqlalchemy
from dotenv import load_dotenv, dotenv_values

# Racine du projet
BASE_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = BASE_DIR / "data" / "raw"

# List des chemin vers les folders Excel
excel_folder = []

files = os.listdir(RAW_DIR)
for file in files:
    if file.endswith('.xlsx'):
        excel_folder.append(RAW_DIR / file)


def extract_from_excel_to_csv(file_path):
    excel_file = pd.ExcelFile(file_path)
    for sheet_name in excel_file.sheet_names:
        excel_sheet_data = excel_file.parse(sheet_name)

        if sheet_name.lower() == file_path.replace('.xlsx', '').lower():
            csv_file_name = f"{  file_path.replace('.xlsx', '').lower()  }.csv"
        else:
            csv_file_name = f"{  file_path.replace('.xlsx', '').lower()  }-{  sheet_name.replace(' ', '_').lower()  }.csv"

        excel_sheet_data.to_csv(BASE_DIR / "data" / "raw" / "csv_files" / csv_file_name, index=False)

    return


def exctrat_everything():
    for file in excel_folder:
        extract_from_excel_to_csv(file)
    return


def main():
    parser = argparse.ArgumentParser(description='etl exctraction script')
    parser.add_argument('command', choices=[
        '', 'path'
    ], help='Management command to execute')
    args = parser.parse_args()

    if args.command == '':
        exctrat_everything()
    elif args.command == 'path':
        input_path = input("\n Enter the path of the Excel file: ")
        print(f"\n Extracting data from {input_path}...\n")
        extract_from_excel_to_csv(input_path)


if __name__ == "__main__":
    main()
    print("✅ excell to csv extraction done successfully!")



# Chemin vers les fichiers Excel
#CUSTOMER_FILE = CUSTOMER_FOLDER / "Customers.xlsx"
#
#EMPLOYEE_FILE = EMPLOYEE_FOLDER / "Employees.xlsx"
#EMPLOYEE_PRIV_FILE = EMPLOYEE_FOLDER / "Employee Privileges.xlsx"
#
#INVENTORY_TRANS_TYPE_FILE = INVENTORY_FOLDER / "Inventory Transaction Types.xlsx"
#INVENTORY_TRANS_FILE = INVENTORY_FOLDER / "Inventory Transactions.xlsx"
#INVOICE_FILE = INVENTORY_FOLDER / "Invoices.xlsx"
#
#ORDER_FILE = ORDER_FOLDER / "Orders.xlsx"
#ORDER_DETAIL_FILE = ORDER_FOLDER / "Order Details.xlsx"
#ORDER_DETAIL_STATUS_FILE = ORDER_FOLDER / "Order Details Status.xlsx"
#ORDER_TAX_STATUS_FILE = ORDER_FOLDER / "Order Tax Statuses.xlsx"
#PRIVILEGES_FILE = ORDER_FOLDER / "Privileges.xlsx"
#
#PRODUCT_CATEGORY_FILE = PRODUCT_FOLDER / "Product Categories.xlsx"
#
#PURCHASE_ORDER_FILE = PURCHASE_ORDER_FOLDER / "Purchase Orders.xlsx"
#PURCHASE_ORDER_DETAIL_FILE = PURCHASE_ORDER_FOLDER / "Purchase Order Details.xlsx"
#PURCHASE_ORDER_STATUS_FILE = PURCHASE_ORDER_FOLDER / "Purchase Order Status.xlsx"
#
#SALES_FILE = BASE_DIR / "data" / "raw" / "Sales Reports.xlsx"
#SHIPPERS_FILE = BASE_DIR / "data" / "raw" / "Shippers.xlsx"
#STRING_FILE = BASE_DIR / "data" / "raw" / "Strings.xlsx"
#SUPPLIERS_FILE = BASE_DIR / "data" / "raw" / "Suppliers.xlsx"
#
#PRODUCT_FILE = PRODUCT_FOLDER / "Products.xlsx"

