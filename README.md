# E-Commerce Lakehouse Data Engineering Project

An end-to-end data engineering project that ingests e-commerce data from REST APIs and processes it using Python, PySpark, SQL, Databricks, and Delta Lake.

## Project Overview

This project demonstrates an E-Commerce Lakehouse pipeline using the Medallion Architecture (Bronze, Silver, and Gold).

Data is extracted from the Fake Store API, stored as raw JSON files, transformed using PySpark, and organized into Delta tables for analytical reporting.

## Architecture

```text
Fake Store REST API
        |
        v
Python API Ingestion
        |
        v
Raw JSON Data
        |
        v
Bronze Layer
        |
        v
Silver Layer
(Cleansing and Validation)
        |
        v
Gold Layer
(Aggregated Analytics)
        |
        v
SQL Reports
```

## Technologies Used

- Python
- REST API
- PySpark
- Apache Spark
- Azure Databricks concepts
- Delta Lake
- SQL
- Git and GitHub
- GitHub Actions
- Pytest

## Data Sources

Data is extracted from these Fake Store API endpoints:

- Products: `https://fakestoreapi.com/products`
- Users: `https://fakestoreapi.com/users`
- Carts: `https://fakestoreapi.com/carts`

## Medallion Architecture

### 1. Bronze Layer

- Ingested raw products, users, and carts data.
- Stored the ingested data in Delta tables.
- Preserved source data for further processing.

### 2. Silver Layer

- Applied data transformations using PySpark.
- Cleaned and validated records.
- Checked duplicate product IDs and missing values.
- Created structured Silver Delta tables.
- Implemented incremental loading and CDC tests.

### 3. Gold Layer

Created analytical tables:

- `gold_customer_summary`
- `gold_product_sales`

These tables provide customer-level and product-level aggregated metrics.

## Change Data Capture (CDC)

Implemented Delta Lake MERGE operations to demonstrate:

- INSERT: Adding new product records.
- UPDATE: Updating existing product information.
- DELETE: Removing records based on CDC input.

Verified the operations using Delta transaction history.

## Data Quality and Validation

Performed data quality checks for:

- Total record counts.
- Duplicate records.
- Missing values.
- Unique product IDs.
- Null values in important columns.

### Verified Results

| Table | Records | Validation |
|---|---:|---|
| Bronze Products | 21 | Verified |
| Silver Products | 21 | Passed |
| Gold Product Sales | 10 | Passed |
| Gold Customer Summary | 5 | Passed |

The Gold data quality results showed zero duplicate records and zero missing values in the validated checks.

## Performance Optimization

- Explored Spark execution plans using `EXPLAIN FORMATTED`.
- Executed Delta Lake `OPTIMIZE`.
- Reviewed Delta transaction history and file compaction metrics.

## GitHub Actions CI

Configured GitHub Actions to:

1. Check out the repository.
2. Set up Python.
3. Install dependencies.
4. Execute automated Pytest tests.

**Test result:** 2 tests passed.

Note: The current GitHub Actions workflow runs automated Python tests. Automatic Databricks deployment is not configured.

## Project Setup

### 1. Clone the repository

```bash
git clone https://github.com/soura827/ecommerce-lakehouse.git
cd ecommerce-lakehouse
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate on Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Run API ingestion

```bash
python ingestion/api_extraction.py
```

### 5. Run automated tests

```bash
python -m pytest tests/ -v
```

## Repository Structure

```text
ecommerce-lakehouse/
│
├── data/
├── databricks/
├── devops/
├── docker/
├── docs/
├── ingestion/
│   ├── api_extraction.py
│   └── csv_extraction.py
├── optimization/
├── quality/
├── scripts/
├── sql/
├── tests/
│   └── test_csv_extraction.py
├── .github/
│   └── workflows/
│       └── ci.yml
├── .gitignore
└── requirements.txt
```

## Key Learning Outcomes

- Building an end-to-end data ingestion pipeline.
- Working with REST APIs and JSON data.
- Understanding Bronze, Silver, and Gold architecture.
- Performing PySpark transformations.
- Working with Delta Lake tables and transaction history.
- Implementing CDC using MERGE operations.
- Performing data quality validation.
- Understanding Spark query execution and optimization.
- Automating Python tests using GitHub Actions.

## Project Status

Core ingestion, transformation, analytical tables, CDC testing, data quality validation, and automated Python testing have been implemented and verified.

This is a self-initiated learning and portfolio project.

## Author

**Soura Prathap Kareyagari**

GitHub: https://github.com/soura827

LinkedIn: https://linkedin.com/in/souraprathap/
