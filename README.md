# Retail Sales ETL Pipeline

## Overview

This project demonstrates a production-style ETL (Extract, Transform, Load) pipeline built with Python.

The pipeline reads raw sales data from a CSV file, validates the data, performs business transformations, loads the processed data into a SQLite database, and generates summary reports.

## Features

- Extract sales data from CSV
- Validate data quality
- Transform data by calculating revenue
- Load cleaned data into SQLite
- Generate sales summary report
- Logging for pipeline execution

## Technologies

- Python 3
- Pandas
- SQLite
- Logging
- Git
- GitHub

## Project Structure

```
sales-data-pipeline/
│
├── data/
│   └── sales_data.csv
│
├── logs/
│   └── pipeline.log
│
├── output/
│   ├── clean_sales_data.csv
│   ├── sales.db
│   └── sales_summary.csv
│
├── src/
│   ├── config.py
│   ├── extract.py
│   ├── validate.py
│   ├── transform.py
│   ├── load.py
│   ├── logger.py
│   └── pipeline.py
│
├── README.md
├── requirements.txt
├── .gitignore
└── LICENSE
```

## ETL Workflow

1. Extract raw sales data
2. Validate data quality
3. Transform data
4. Load data into SQLite
5. Generate summary report

## How to Run

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the pipeline:

```bash
python src/pipeline.py
```

## Output

- Cleaned sales CSV
- SQLite database
- Sales summary report
- Pipeline log