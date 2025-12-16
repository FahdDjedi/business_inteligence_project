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
```

3. Lancer les scripts ETL

```bash
python scripts/etl_extract.py
python scripts/etl_transform.py
python scripts/etl_load.py
```

Ou ouvrir le notebook :

```bash
jupyter notebook notebooks/etl_analysis.ipynb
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
