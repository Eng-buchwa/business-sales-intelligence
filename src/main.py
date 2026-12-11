
from pathlib import Path

from pathlib import Path

from src.data_loader import load_sales_data
from src.data_cleaning import clean_sales_data

from src.analysis import (
    calculate_total_revenue,
    calculate_total_quantity,
    get_product_performance,
    get_category_performance,
    get_monthly_sales,
)

from src.visualization import (
    plot_revenue_by_product,
    plot_revenue_by_category,
    plot_monthly_sales,
    plot_quantity_vs_revenue,
)

def main():
    print("=" * 50)
    print("BUSINESS SALES INTELLIGENCE SYSTEM")
    print("=" * 50)

    # 1. Load raw data
    df = load_sales_data("data/raw/sales.csv")

    # 2. Clean data
    cleaned_df = clean_sales_data(df)

    # 3. Save processed data
    output_path = Path("data/processed/cleaned_sales.csv")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    cleaned_df.to_csv(output_path, index=False)

    # 4. Calculate business metrics
    total_revenue = calculate_total_revenue(cleaned_df)
    total_quantity = calculate_total_quantity(cleaned_df)

    print("\nBUSINESS OVERVIEW")
    print("-" * 50)
    print(f"Total Revenue: TZS {total_revenue:,.2f}")
    print(f"Total Quantity Sold: {total_quantity:,}")

    # 5. Product performance
    product_summary = get_product_performance(cleaned_df)

    print("\nPRODUCT PERFORMANCE")
    print(product_summary.to_string(index=False))

    # 6. Category performance
    category_summary = get_category_performance(cleaned_df)

    print("\nCATEGORY PERFORMANCE")
    print(category_summary.to_string(index=False))

    # 7. Monthly performance
    monthly_summary = get_monthly_sales(cleaned_df)

    print("\nMONTHLY SALES")
    print(monthly_summary.to_string(index=False))

    # 8. Generate charts
    plot_revenue_by_product(product_summary)
    plot_revenue_by_category(category_summary)
    plot_monthly_sales(monthly_summary)
    plot_quantity_vs_revenue(cleaned_df)

    print("\nAll charts generated successfully!")
    print("Check outputs/charts/")

    print("\nProject execution completed!")


if __name__ == "__main__":
    main()
