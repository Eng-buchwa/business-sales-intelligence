# Business Sales Intelligence System

A Python-based data analysis project that transforms raw business sales data into meaningful business insights through data cleaning, exploratory data analysis (EDA), statistical analysis, and visualization.

This project is part of my practical journey toward becoming an AI/ML Engineer.

## Project Overview

The Business Sales Intelligence System analyzes sales transactions to understand business performance across products, categories, and months.

It processes raw CSV data, handles missing and duplicate records, calculates revenue, and generates visual reports.

## Features

- Load sales data from CSV files.
- Clean and validate sales records.
- Handle missing values and duplicate transactions.
- Calculate total revenue and quantity sold.
- Analyze product performance.
- Analyze category performance.
- Analyze monthly sales trends.
- Generate business intelligence charts.
- Automated tests using pytest.

## Technology Stack

- **Python 3.12**
- **NumPy** – Numerical computing.
- **Pandas** – Data manipulation and analysis.
- **Matplotlib** – Data visualization.
- **Seaborn** – Statistical visualization.
- **Pytest** – Automated testing.
- **Ruff** – Code quality and formatting.
- **uv** – Python project and dependency management.
- **Git & GitHub** – Version control.

## Project Structure

```text
machine-learning1/
├── data/
│   └── raw/
│       └── sales.csv
├── outputs/
│   └── charts/
├── src/
│   ├── __init__.py
│   ├── data_loader.py
│   ├── data_cleaning.py
│   ├── analysis.py
│   ├── visualization.py
│   └── main.py
├── tests/
│   ├── __init__.py
│   ├── test_analysis.py
│   ├── test_data_cleaning.py
│   └── test_data_loader.py
├── pyproject.toml
├── uv.lock
└── README.md
```

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/Eng-buchwa/business-sales-intelligence.git
cd business-sales-intelligence
```

### 2. Install dependencies

```bash
uv sync
```

### 3. Run the project

```bash
uv run python -m src.main
```

### 4. Run automated tests

```bash
uv run pytest -v
```

### 5. Check code quality

```bash
uv run ruff check src tests
uv run ruff format --check src tests
```

## Analysis Results

The sample dataset contains 20 original sales records. After cleaning, 19 valid records remain.

| Metric | Result |
|---|---:|
| Total revenue | TZS 60,475,000 |
| Total quantity sold | 180 |
| Valid transactions | 19 |
| Top revenue product | Phone |
| Top revenue category | Electronics |

## Visualizations

The project generates charts for:

- Product revenue performance.
- Category revenue comparison.
- Monthly sales trends.
- Quantity versus revenue analysis.

Generated charts are saved in `outputs/charts/`.

## Testing

The project includes automated tests for:

- Data loading.
- Missing-value cleaning.
- Revenue calculation.
- Total revenue and quantity calculations.
- Product and category performance.
- Monthly sales analysis.

**Current test result: 8 tests passing.**

## Learning Objectives

Through this project, I practiced:

- Python programming for data analysis.
- NumPy and Pandas.
- Data cleaning and preprocessing.
- Exploratory Data Analysis (EDA).
- Statistical summaries.
- Data visualization.
- Automated testing.
- Python code quality and formatting.

## Author

**Nicolaus Gilbert Buchwa**

Software Engineering Graduate | AI & Machine Learning Learner

GitHub: [Eng-buchwa](https://github.com/Eng-buchwa)