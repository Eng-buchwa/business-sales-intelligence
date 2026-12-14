import pandas as pd

from src.analysis import (
    calculate_total_quantity,
    calculate_total_revenue,
    get_category_performance,
    get_monthly_sales,
    get_product_performance,
)


def sample_sales_data():
    return pd.DataFrame(
        {
            "date": pd.to_datetime(
                [
                    "2026-01-02",
                    "2026-01-15",
                    "2026-02-05",
                ]
            ),
            "product": ["Laptop", "Phone", "Laptop"],
            "category": ["Electronics", "Electronics", "Electronics"],
            "quantity": [2, 3, 1],
            "unit_price": [1000, 500, 1000],
            "revenue": [2000, 1500, 1000],
        }
    )


def test_calculate_total_revenue():
    df = sample_sales_data()

    result = calculate_total_revenue(df)

    assert result == 4500


def test_calculate_total_quantity():
    df = sample_sales_data()

    result = calculate_total_quantity(df)

    assert result == 6


def test_get_product_performance():
    df = sample_sales_data()

    result = get_product_performance(df)

    assert result.iloc[0]["product"] == "Laptop"
    assert result.iloc[0]["total_revenue"] == 3000


def test_get_category_performance():
    df = sample_sales_data()

    result = get_category_performance(df)

    assert result.iloc[0]["category"] == "Electronics"
    assert result.iloc[0]["total_revenue"] == 4500


def test_get_monthly_sales():
    df = sample_sales_data()

    result = get_monthly_sales(df)

    assert len(result) == 2
    assert result.iloc[0]["month"] == "2026-01"
    assert result.iloc[0]["total_revenue"] == 3500
    assert result.iloc[1]["month"] == "2026-02"
    assert result.iloc[1]["total_revenue"] == 1000
