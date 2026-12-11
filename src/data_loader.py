
import pandas as pd


def load_sales_data(file_path: str) -> pd.DataFrame:
    """
    Load sales data from a CSV file.
    """
    df = pd.read_csv(file_path)

    print(f"Successfully loaded {len(df)} sales records.")

    return df
