import pandas as pd

from src.data_cleaning import clean_sales_data


def test_clean_sales_data_removes_missing_values():
    data = {
        "transaction_id": ["T001", "T002", "T003"],
        "date": ["2026-01-01", "2026-01-02", "2026-01-03"],
        "product": ["Laptop", "Phone", "Tablet"],
        "category": ["Electronics", "Electronics", "Electronics"],
        "quantity": [2, None, 5],
        "unit_price": [1000, 800, 500],
    }

    df = pd.DataFrame(data)

    result = clean_sales_data(df)

    assert len(result) == 2
    assert result["quantity"].isna().sum() == 0


def test_clean_sales_data_calculates_revenue():
    data = {
        "transaction_id": ["T001"],
        "date": ["2026-01-01"],
        "product": ["Laptop"],
        "category": ["Electronics"],
        "quantity": [2],
        "unit_price": [1500],
    }

    df = pd.DataFrame(data)

    result = clean_sales_data(df)

    assert result.iloc[0]["revenue"] == 3000
