# Name: Priyanshu Patel
# Roll No: RU-25-11051
# Unit: 5
# Question No: 5.1
# Program: End-to-End Sales Data Cleaning & Aggregation

import numpy as np
import pandas as pd

RAW_FILE = "sales_raw.csv"
CLEAN_FILE = "sales_cleaned.csv"
REGIONS = ["North", "South", "East", "West"]
PRODUCTS = {
    "Electronics": {"Laptop": 55000, "Phone": 18000, "Tablet": 25000},
    "Grocery": {"Rice": 60, "Oil": 150, "Tea": 240},
}


def build_raw_dataset(path):
    """Create a sales dataset with NaN values and 2 duplicate rows, save as CSV."""
    rng = np.random.default_rng(seed=3)
    rows = []
    start = pd.Timestamp("2026-01-01")
    for i in range(15):
        category = rng.choice(list(PRODUCTS))
        product = rng.choice(list(PRODUCTS[category]))
        rows.append({
            "Order_ID": f"ORD{1001 + i}",
            "Date": (start + pd.Timedelta(days=int(rng.integers(0, 300)))).strftime("%Y-%m-%d"),
            "Region": rng.choice(REGIONS),
            "Category": category,
            "Product": product,
            "Units_Sold": int(rng.integers(1, 20)),
            "Unit_Price": PRODUCTS[category][product],
        })
    df = pd.DataFrame(rows)
    df.loc[2, "Units_Sold"] = np.nan    # intentional missing values
    df.loc[6, "Unit_Price"] = np.nan
    df.loc[10, "Region"] = np.nan
    df.loc[13, "Units_Sold"] = np.nan
    df = pd.concat([df, df.iloc[[1, 8]]], ignore_index=True)  # 2 duplicate rows
    df.to_csv(path, index=False)
    return df


def clean(df):
    """Remove duplicates, impute missing values, and compute derived columns."""
    rows_before = len(df)
    df = df.drop_duplicates().copy()
    duplicates_removed = rows_before - len(df)

    df["Units_Sold"] = df["Units_Sold"].fillna(df["Units_Sold"].median())
    df["Unit_Price"] = df.groupby("Product")["Unit_Price"].transform(
        lambda s: s.fillna(s.median())
    )
    df["Region"] = df["Region"].fillna(df["Region"].mode()[0])
    df["Units_Sold"] = df["Units_Sold"].astype(int)
    df["Date"] = pd.to_datetime(df["Date"])

    # Series arithmetic: multiplication aligns on the index
    df["Total_Sales"] = df["Units_Sold"] * df["Unit_Price"]

    # Data alignment demo: a bonus series indexed by Order_ID only partly matches
    bonus = pd.Series({"ORD1001": 500, "ORD1005": 750}, name="Bonus")
    df = df.set_index("Order_ID")
    df["Bonus"] = bonus.reindex(df.index).fillna(0)
    df["Net_Sales"] = df["Total_Sales"] + df["Bonus"]
    df = df.reset_index()
    return df, duplicates_removed


def main():
    pd.set_option("display.width", 120)
    pd.set_option("display.max_columns", 20)

    build_raw_dataset(RAW_FILE)
    raw = pd.read_csv(RAW_FILE)
    print(f"Raw rows: {len(raw)} | Missing values per column:")
    print(raw.isna().sum().to_string(), "\n")

    df, removed = clean(raw)
    print(f"Duplicate rows removed: {removed} | Rows after cleaning: {len(df)}")
    print(f"Missing values after cleaning: {int(df.isna().sum().sum())}\n")

    print("loc filter (North region, 10+ units):")
    print(df.loc[(df["Region"] == "North") & (df["Units_Sold"] >= 10),
                 ["Order_ID", "Product", "Units_Sold", "Total_Sales"]].to_string(index=False), "\n")

    print("iloc slice (first 5 rows, first 4 columns):")
    print(df.iloc[:5, :4].to_string(index=False), "\n")

    print("Grouped summary by Region:")
    print(df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"]).round(2), "\n")

    print("Grouped summary by Category:")
    print(df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"]).round(2), "\n")

    print("describe():")
    print(df[["Units_Sold", "Unit_Price", "Total_Sales"]].describe().round(2))

    df.to_csv(CLEAN_FILE, index=False)
    print(f"\nCleaned data saved to {CLEAN_FILE}")


if __name__ == "__main__":
    main()
