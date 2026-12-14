import pandas as pd


def calculate_total_revenue(df: pd.DataFrame) -> float:
    """Calculate total business revenue."""
    return df["revenue"].sum()


def calculate_total_quantity(df: pd.DataFrame) -> int:
    """Calculate total units sold."""
    return int(df["quantity"].sum())


def get_product_performance(df: pd.DataFrame) -> pd.DataFrame:
    """Summarize sales performance by product."""

    summary = (
        df.groupby("product")
        .agg(
            total_quantity=("quantity", "sum"),
            total_revenue=("revenue", "sum"),
            average_price=("unit_price", "mean"),
        )
        .reset_index()
    )

    return summary.sort_values(by="total_revenue", ascending=False)


def get_category_performance(df: pd.DataFrame) -> pd.DataFrame:
    """Summarize sales performance by category."""

    summary = (
        df.groupby("category")
        .agg(total_quantity=("quantity", "sum"), total_revenue=("revenue", "sum"))
        .reset_index()
    )

    return summary.sort_values(by="total_revenue", ascending=False)


def get_monthly_sales(df: pd.DataFrame) -> pd.DataFrame:
    """Calculate monthly revenue."""

    monthly = df.copy()

    monthly["month"] = monthly["date"].dt.to_period("M").astype(str)

    return (
        monthly.groupby("month")
        .agg(total_revenue=("revenue", "sum"), total_quantity=("quantity", "sum"))
        .reset_index()
    )
