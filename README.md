# 📊 Projet Business Intelligence – Northwind

## 🧠 Description du projet

Ce projet consiste à concevoir une **solution complète de Business Intelligence (BI)** basée sur la base de données **Northwind**. L’objectif est d’extraire, transformer et analyser les données à l’aide d’un **ETL développé en Python**, puis de présenter les résultats sous forme de **tableaux de bord analytiques** afin d’aider à la prise de décision.

Le projet est réalisé **en monôme (individuel)** et respecte les exigences pédagogiques du module BI.

---

## 🎯 Objectifs

* Comprendre les principes de la **Business Intelligence**
* Mettre en œuvre un **processus ETL (Extract – Transform – Load)** en Python
* Analyser les données commerciales de Northwind
* Créer des **indicateurs clés de performance (KPI)**
* Visualiser les résultats à l’aide de graphiques

---

## 🗂️ Arborescence du projet

```
projet_bi_northwind/
│
├── data/            # Données extraites et transformées (CSV)
├── scripts/         # Scripts Python ETL
├── notebooks/       # Notebooks Jupyter (analyse et tests)
├── figures/         # Graphiques et visualisations
├── reports/         # Rapport final (PDF)
├── video/           # Vidéo de présentation du projet
├── README.md        # Documentation du projet
```

---

## 🔄 Architecture ETL

### 1️⃣ Extract

* Connexion à la base **Northwind** (SQL Server / Access)
* Extraction des tables principales :

  * Customers
  * Orders
  * Order_Details
  * Products
  * Employees
  * Suppliers

### 2️⃣ Transform

* Nettoyage des données
* Conversion des types (dates, nombres)
* Fusion des tables
* Calcul des indicateurs (chiffre d’affaires, ventes par période, etc.)

### 3️⃣ Load

* Sauvegarde des données transformées en fichiers CSV
* Utilisation des données pour l’analyse et la visualisation

---

## 📈 Indicateurs analysés (exemples)

* Chiffre d’affaires total
* Ventes par mois
* Ventes par pays
* Top 5 produits les plus vendus
* Top 5 clients

---

## 🛠️ Technologies utilisées

* **Python 3**
* Bibliothèques :

  * pandas
  * numpy
  * pyodbc / sqlalchemy
  * matplotlib / seaborn
* SQL Server / Microsoft Access
* Jupyter Notebook

---

## ▶️ Comment exécuter le projet

1. Cloner le dépôt Git

```bash
git clone <url_du_dépôt>
cd projet_bi_northwind
```

2. Installer les dépendances

```bash
pip install pandas numpy pyodbc matplotlib seaborn
...
...
```

3. Lancer les scripts ETL

```bash
python scripts/etl_extract.py all
python scripts/etl_transform.py
python scripts/etl_load.py
python scripts/analysis_kpi.py
python scripts/database_save.py
```

Ou ouvrir le notebook :

```bash
jupyter notebook notebooks/analysis_dashboard.ipynb
```

---

## 📄 Livrables

* ✔️ Rapport détaillé (PDF)
* ✔️ Scripts Python ETL
* ✔️ Tableaux de bord et graphiques
* ✔️ Vidéo de présentation (capture écran + voix)
* ✔️ README.md

---

## 🧑‍🎓 Auteur

* **Nom :** Djedi Fahd
* **Filière :** ING3 Sécurité
* **Année universitaire :** 2025 / 2026

---

## 📝 Remarque

Ce projet a pour but pédagogique de démontrer la maîtrise des concepts de **Business Intelligence**, **ETL** et **analyse de données** à l’aide de Python.



business_inteligence_project/
│
├── data/
│   ├── final/
│   │   ├── kpi_total_revenue.csv
│   │   ├── kpi_revenue_by_product.csv
│   │   ├── kpi_best_selling_product.csv
│   │   ├── kpi_most_profitable_product.csv
│   │   ├── kpi_revenue_by_category.csv
│   │   ├── kpi_best_customer.csv
│   │   ├── kpi_customers_by_country.csv
│   │   ├── kpi_revenue_by_employee.csv
│   │   ├── kpi_top_5_employees.csv
│   │   ├── kpi_employee_of_the_month.csv
│   │   └── kpi_employee_performance_by_country.csv 
│   ├── processed/
│   │   ├── clean_sales.csv.csv
│   │   ├── clean_orders.csv
│   │   ├── clean_products.csv
│   │   ├── clean_customers.csv
│   │   └── clean_employees.csv
│   ├── raw/
│   │   ├── Customers.xlsx
│   │   ├── Employees.xlsx
│   │   ├── Order Details.xlsx
│   │   ├── Orders.xlsx
│   │   ├── employee privileges.xlsx
│   │   ├── inventory transaction types.xlsx
│   │   ├── inventory transactions.xlsx
│   │   ├── invoices.xlsx
│   │   ├── order detailes status.xlsx
│   │   ├── order tax status.xlsx
│   │   ├── privileges.xlsx
│   │   ├── Products.xlsx
│   │   ├── purchased order details.xlsx
│   │   ├── purchased order status.xlsx
│   │   ├── purchased order.xlsx
│   │   ├── sales.xlsx
│   │   ├── shippers.xlsx
│   │   ├── strings.xlsx
│   │   ├── suppliers.xlsx
│   │   └── csv_files/
│   │       ├── Customers.csv
│   │       ├── Employees.csv
│   │       ├── Order Details.csv
│   │       ├── Orders.csv
│   │       ├── employee privileges.csv
│   │       ├── inventory transaction types.csv
│   │       ├── inventory transactions.csv
│   │       ├── invoices.csv
│   │       ├── order detailes status.csv
│   │       ├── order tax status.csv
│   │       ├── privileges.csv
│   │       ├── Products.csv
│   │       ├── purchased order details.csv
│   │       ├── purchased order status.csv
│   │       ├── purchased order.csv
│   │       ├── sales.csv
│   │       ├── shippers.csv
│   │       ├── strings.csv
│   │       └── suppliers.csv
├── figures/
│   ├── total_revenue.png
│   ├── revenue_by_product.png
│   ├── best_selling_product.png
│   ├── sales_by_country.png
│   ├── revenue_by_employee.png
│   ├── employee_of_the_month.png
│   ├── best_customer.png
│   └── revenue_by_category.png
│
├── notebooks/
│   ├── analysis_dashboard.ipynb
│
├── reportq/
│   ├── report.pdf
│
├── scripts/
│   ├── analysis_kpi.py
│   ├── etl_extract.py
│   ├── etl_load.py
│   ├── database_save.py
│   └── etl_transform.py
│
├── video/
│   ├── presentation.mp4
│
├── .env
│
├── .gitignore
│
├── README.md
│
└── requirements.txt


