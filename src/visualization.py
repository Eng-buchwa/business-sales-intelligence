
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
from pathlib import Path


# Output directory
CHART_DIR = Path("outputs/charts")
CHART_DIR.mkdir(parents=True, exist_ok=True)

# Chart styling
sns.set_theme(style="whitegrid")


def plot_revenue_by_product(summary: pd.DataFrame):
    """Visualize total revenue by product."""

    plt.figure(figsize=(10, 6))

    sns.barplot(
        data=summary,
        x="product",
        y="total_revenue"
    )

    plt.title("Total Revenue by Product")
    plt.xlabel("Product")
    plt.ylabel("Revenue (TZS)")
    plt.xticks(rotation=45)

    plt.tight_layout()
    plt.savefig(CHART_DIR / "revenue_by_product.png")
    plt.close()


def plot_revenue_by_category(summary: pd.DataFrame):
    """Visualize total revenue by category."""

    plt.figure(figsize=(8, 6))

    sns.barplot(
        data=summary,
        x="category",
        y="total_revenue"
    )

    plt.title("Total Revenue by Category")
    plt.xlabel("Category")
    plt.ylabel("Revenue (TZS)")

    plt.tight_layout()
    plt.savefig(CHART_DIR / "revenue_by_category.png")
    plt.close()


def plot_monthly_sales(monthly: pd.DataFrame):
    """Visualize monthly revenue trends."""

    plt.figure(figsize=(10, 6))

    sns.lineplot(
        data=monthly,
        x="month",
        y="total_revenue",
        marker="o"
    )

    plt.title("Monthly Revenue Trend")
    plt.xlabel("Month")
    plt.ylabel("Revenue (TZS)")

    plt.tight_layout()
    plt.savefig(CHART_DIR / "monthly_revenue.png")
    plt.close()


def plot_quantity_vs_revenue(df: pd.DataFrame):
    """Visualize quantity versus revenue."""

    plt.figure(figsize=(10, 6))

    sns.scatterplot(
        data=df,
        x="quantity",
        y="revenue",
        hue="category",
        s=100
    )

    plt.title("Quantity Sold vs Revenue")
    plt.xlabel("Quantity Sold")
    plt.ylabel("Revenue (TZS)")

    plt.tight_layout()
    plt.savefig(CHART_DIR / "quantity_vs_revenue.png")
    plt.close()
