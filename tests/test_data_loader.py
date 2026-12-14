import pandas as pd

from src.data_loader import load_sales_data


def test_load_sales_data(tmp_path):
    # Arrange: create a temporary CSV file
    data = pd.DataFrame(
        {
            "transaction_id": ["T001", "T002"],
            "product": ["Laptop", "Phone"],
            "quantity": [2, 3],
        }
    )

    file_path = tmp_path / "sales.csv"
    data.to_csv(file_path, index=False)

    # Act: load the CSV
    result = load_sales_data(file_path)

    # Assert: verify the loaded data
    assert len(result) == 2
    assert list(result.columns) == ["transaction_id", "product", "quantity"]
    assert result.iloc[0]["product"] == "Laptop"
