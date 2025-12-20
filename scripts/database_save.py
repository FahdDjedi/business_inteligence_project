import argparse
import os
from pathlib import Path
import pandas as pd
import mysql.connector
from dotenv import load_dotenv, dotenv_values

BASE_DIR = Path(__file__).resolve().parent.parent
RAW_CSV_DIR = BASE_DIR / "data" / "raw" / "csv_files"

PROC_DIR = BASE_DIR / "data" / "processed"

FINAL_DIR = BASE_DIR / "data" / "final"


# ===============================
# CONFIGURATION
# ===============================
load_dotenv()
DB_HOST = os.getenv("DB_HOST")
DB_PORT = int(os.getenv("DB_PORT", 3306))
DB_NAME = os.getenv("DB_NAME")
DB_USER = os.getenv("DB_USER")
DB_PASS = os.getenv("DB_PASS")

database = mysql.connector.connect(
    host=DB_HOST,
    port=DB_PORT,
    user=DB_USER,
    password=DB_PASS
)
cursor = database.cursor()
cursor.execute(f"USE `{DB_NAME}`")

# ===============================
# FONCTIONS
# ===============================

def map_dtype(dtype):
    cursor.execute(f"USE `{DB_NAME}`")
    """Map pandas dtype to MySQL dtype"""
    if "int" in str(dtype):
        return "INT"
    elif "float" in str(dtype):
        return "DECIMAL(15,2)"
    else:
        return "VARCHAR(255)"


def save_csv_to_mysql(csv_path):
    cursor.execute(f"USE `{DB_NAME}`")
    table_name = csv_path.stem  # filename without .csv
    df = pd.read_csv(csv_path)

    if df.empty:
        print(f"⚠️ {table_name} is empty — skipped")
        return

    # Nettoyage colonnes
    df.columns = df.columns.str.strip().str.lower()

    # DROP TABLE
    cursor.execute(f"DROP TABLE IF EXISTS `{table_name}`")

    # CREATE TABLE
    columns_sql = []
    for col, dtype in df.dtypes.items():
        sql_type = map_dtype(dtype)
        columns_sql.append(f"`{col}` {sql_type}")

    create_table_sql = f"""
    CREATE TABLE `{table_name}` (
        {", ".join(columns_sql)}
    )
    """
    cursor.execute(create_table_sql)

    # INSERT DATA
    placeholders = ", ".join(["%s"] * len(df.columns))
    insert_sql = f"""
    INSERT INTO `{table_name}` ({", ".join(df.columns)})
    VALUES ({placeholders})
    """

    cursor.executemany(insert_sql, df.values.tolist())
    database.commit()

    print(f"✅ Table `{table_name}` inserted ({len(df)} rows)")


# ===============================
# MAIN
# ===============================

def main():
    cursor.execute(f"USE `{DB_NAME}`")
    print("📊 Loading KPI CSVs into MySQL...\n")

    for file in FINAL_DIR.glob("kpi_*.csv"):
        save_csv_to_mysql(file)

    print("\n✅ All KPI files successfully saved to MySQL")


if __name__ == "__main__":
    main()