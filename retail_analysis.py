'''
Jackson McClean
IS 303 - A06

Retail Sales Analysis
Analyze revenue by category, monthly trends, and top products

Inputs:
- retail_sales.csv: 55 rows, columns: date, store, product, category, quantity, unit_price

Processes:
- load_data(): reads CSV into DataFrame
- clean_data(): drops rows with missing quantity, converts date column,
  changes store to title case, makes each price a float
- validate_data(): checks for missing quantities or prices
- analyze_data(): groupby revenue for category, monthly revenue, and top products
- create_chart(): bar chart of revenue by category

Outputs:
- Revenue by category (printed table)
- Monthly revenue (printed table)
- Bar chart saved as revenue_by_category.png
'''

import pandas as pd
import matplotlib.pyplot as plt


def load_data(filepath):
    """Load CSV and return a DataFrame."""
    df = pd.read_csv(filepath)
    print(f"Loaded {len(df)} rows from {filepath}")
    print(df.head())
    print(df.shape)
    print(df.info())
    return df


def clean_data(df):
    """Clean the data: handle missing values, fix types, standardize."""
    df = df.dropna(subset=["quantity"])
    df["date"] = pd.to_datetime(df["date"])
    df["store"] = df["store"].str.title()
    df["unit_price"] = df["unit_price"].str.replace("$", "").astype(float)
    df["revenue"] = df["quantity"] * df["unit_price"]
    print(f"After cleaning: {len(df)} rows")
    return df


def validate_data(df):
    """Run assert checks to verify cleaning worked."""
    assert df["unit_price"].notna().all(), "Prices still have missing values"
    assert df["quantity"].notna().all(), "Quantities still have missing values"
    assert len(df) > 0, "DataFrame is empty after cleaning"
    print("All validation checks passed")


def analyze_data(df):
    """Analyze revenue by category, month, and top products."""
    rbc = df.groupby("category")["revenue"].sum().sort_values(ascending=False)
    print("\n=== Revenue by Category ===")
    print(rbc)

    df["month"] = df["date"].dt.to_period("M")
    mr = df.groupby("month")["revenue"].sum()
    print("\n=== Monthly Revenue ===")
    print(mr)

    tp = df.groupby("product")["revenue"].sum().sort_values(ascending=False).head(10)
    print("\n=== Top 10 Products by Revenue ===")
    print(tp)

    return rbc


def create_chart(rbc):
    """Create and save a bar chart of revenue by category."""
    rbc.plot(kind="bar", color="skyblue")
    plt.title("Revenue by Category")
    plt.xlabel("Category")
    plt.ylabel("Total Revenue ($)")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig("revenue_by_category.png")
    plt.show()
    print("\nChart saved as revenue_by_category.png")


# --- Main Pipeline ---

df = load_data("retail_sales.csv")
df = clean_data(df)
validate_data(df)
rbc = analyze_data(df)
create_chart(rbc)