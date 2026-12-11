
import pandas as pd


def clean_sales_data(df: pd.DataFrame) -> pd.DataFrame:
    """
    Clean and prepare sales data for analysis.
    """

    # Work on a copy of the original dataset
    df = df.copy()

    # Convert date column to datetime
    df["date"] = pd.to_datetime(df["date"], errors="coerce")

    # Remove records with missing essential values
    df = df.dropna(
        subset=[
            "transaction_id",
            "date",
            "product",
            "category",
            "quantity",
            "unit_price"
        ]
    )

    # Remove duplicate transactions using transaction ID
    df = df.drop_duplicates(subset=["transaction_id"])

    # Ensure quantity and price are positive
    df = df[
        (df["quantity"] > 0) &
        (df["unit_price"] > 0)
    ]

    # Calculate revenue
    df["revenue"] = df["quantity"] * df["unit_price"]

    print(f"Cleaned dataset: {len(df)} records remaining.")

    return df
