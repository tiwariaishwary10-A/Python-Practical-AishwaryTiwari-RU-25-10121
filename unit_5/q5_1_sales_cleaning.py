# Name        : Aishwary Tiwari
# Roll Number : Your Roll No
# Unit        : 5 - Data Manipulation & Visualization using Pandas & Matplotlib
# Question No : 5.1 - End-to-End Sales Data Cleaning & Aggregation
#
# Concepts    : Series, DataFrame, indexing (loc / iloc), data alignment,
#               missing values, duplicates, groupby + agg, describe()
"""Requires:  pip install pandas numpy"""

import os

import numpy as np
import pandas as pd

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

pd.set_option("display.width", 200)
pd.set_option("display.max_columns", 20)


def banner(title):
    print("\n" + "=" * 78)
    print(title)
    print("=" * 78)


# --------------------------------------------------------------------------
# 1. Build the raw DataFrame: 16 orders + NaN values + 2 duplicate rows
# --------------------------------------------------------------------------
def build_raw_data():
    rows = [
        ("ORD-1001", "2025-01-03", "North", "Electronics", "Mouse", 12, 799.0),
        ("ORD-1002", "2025-01-05", "South", "Electronics", "Keyboard", 8, 1499.0),
        ("ORD-1003", "2025-01-08", "East", "Furniture", "Chair", 3, 4999.0),
        ("ORD-1004", "2025-01-11", "West", "Stationery", "Notebook", 150, 120.0),
        ("ORD-1005", "2025-01-14", "North", "Electronics", "Monitor", 4, 11999.0),
        ("ORD-1006", "2025-01-17", "South", "Furniture", "Desk", 2, 8999.0),
        ("ORD-1007", "2025-01-20", "East", "Stationery", "Pen Set", 60, 350.0),
        ("ORD-1008", "2025-01-23", "West", "Electronics", "Headphones", 9, 2999.0),
        ("ORD-1009", "2025-01-26", "North", "Stationery", "Marker", 80, 250.0),
        ("ORD-1010", "2025-01-29", "South", "Electronics", "Mouse", 15, 799.0),
        ("ORD-1011", "2025-02-01", "East", "Furniture", "Chair", 5, 4999.0),
        ("ORD-1012", "2025-02-04", "West", "Stationery", "Notebook", 200, 120.0),
        ("ORD-1013", "2025-02-07", "North", "Furniture", "Desk", 1, 8999.0),
        ("ORD-1014", "2025-02-10", "South", "Electronics", "Keyboard", 11, 1499.0),
        ("ORD-1015", "2025-02-13", "East", "Electronics", "Headphones", 6, 2999.0),
        ("ORD-1016", "2025-02-16", "West", "Stationery", "Pen Set", 90, 350.0),
    ]
    columns = ["Order_ID", "Date", "Region", "Category", "Product", "Units_Sold", "Unit_Price"]
    df = pd.DataFrame(rows, columns=columns)
    df["Date"] = pd.to_datetime(df["Date"])

    # --- intentional missing values (NaN) ---
    df.loc[3, "Units_Sold"] = np.nan
    df.loc[12, "Units_Sold"] = np.nan
    df.loc[4, "Unit_Price"] = np.nan
    df.loc[6, "Unit_Price"] = np.nan
    df.loc[9, "Region"] = np.nan
    df.loc[11, "Category"] = np.nan

    # --- 2 intentional duplicate rows (exact copies of rows 0 and 8) ---
    df = pd.concat([df, df.iloc[[0, 8]]], ignore_index=True)
    return df


def main():
    # ---------------------------------------------------------------- 1
    df = build_raw_data()
    banner("1. RAW DATA  (18 rows: 16 orders + 2 duplicates, with NaN values)")
    print(df)
    print("\nMissing values per column:")
    print(df.isna().sum())
    print(f"\nDuplicate rows found: {df.duplicated().sum()}")

    # ---------------------------------------------------------------- 2
    banner("2. REMOVE DUPLICATES")
    before = len(df)
    df = df.drop_duplicates().reset_index(drop=True)
    print(f"Rows before: {before}  |  rows after: {len(df)}  |  removed: {before - len(df)}")

    # ---------------------------------------------------------------- 3
    banner("3. IMPUTE MISSING VALUES  (numeric -> median, categorical -> mode)")
    for col in ["Units_Sold", "Unit_Price"]:
        median = df[col].median()
        print(f"  {col:<11}: {df[col].isna().sum()} missing  -> filled with median = {median}")
        df[col] = df[col].fillna(median)
    for col in ["Region", "Category"]:
        mode = df[col].mode()[0]
        print(f"  {col:<11}: {df[col].isna().sum()} missing  -> filled with mode   = '{mode}'")
        df[col] = df[col].fillna(mode)
    df["Units_Sold"] = df["Units_Sold"].round().astype(int)
    print("\nMissing values after cleaning:", int(df.isna().sum().sum()))

    # ---------------------------------------------------------------- 4
    banner("4. SERIES ARITHMETIC & DATA ALIGNMENT")
    df = df.set_index("Order_ID")                      # label-based index
    units = df["Units_Sold"]                           # Series indexed by Order_ID
    price = df["Unit_Price"]
    total_sales = units * price                        # aligned on Order_ID labels
    print("Total_Sales = Units_Sold * Unit_Price  (first 5):")
    print(total_sales.head())

    # a partial Series: only some orders got a discount -> alignment creates NaN
    discount = pd.Series({"ORD-1003": 1000.0, "ORD-1008": 2500.0, "ORD-1015": 1800.0,
                          "ORD-9999": 500.0})          # ORD-9999 does not exist
    plain = total_sales - discount
    print("\nPlain subtraction  (labels that do not match become NaN):")
    print(plain[plain.isna()].head(3).to_string(), "... and more")
    net_sales = total_sales.sub(discount, fill_value=0)
    print("\nsub(..., fill_value=0) -> unmatched labels keep their original value")
    print(net_sales.loc[["ORD-1001", "ORD-1003", "ORD-1008", "ORD-9999"]])

    df["Total_Sales"] = total_sales                    # assignment aligns on the index
    df["Net_Sales"] = net_sales.drop("ORD-9999")       # drop the stray label
    df["Net_Sales"] = df["Net_Sales"].round(2)
    print("\nCleaned DataFrame:")
    print(df)

    # ---------------------------------------------------------------- 5
    banner("5. SELECTION WITH loc / iloc")
    print("df.loc['ORD-1005']  (one row by label):")
    print(df.loc["ORD-1005"])
    print("\ndf.loc[df['Region'] == 'North', ['Product', 'Units_Sold', 'Total_Sales']]:")
    print(df.loc[df["Region"] == "North", ["Product", "Units_Sold", "Total_Sales"]])
    print("\ndf.loc[df['Total_Sales'] > 30000, ['Region', 'Product', 'Total_Sales']]:")
    print(df.loc[df["Total_Sales"] > 30000, ["Region", "Product", "Total_Sales"]])
    print("\ndf.iloc[:5, :4]  (first 5 rows, first 4 columns by position):")
    print(df.iloc[:5, :4])
    print("\ndf.iloc[-3:, [2, 4, 6]]  (last 3 rows, selected columns by position):")
    print(df.iloc[-3:, [2, 4, 6]])

    # ---------------------------------------------------------------- 6
    banner("6. GROUPED SUMMARIES  (groupby + agg)")
    by_region = df.groupby("Region").agg(
        Orders=("Total_Sales", "count"),
        Units=("Units_Sold", "sum"),
        Sales_Sum=("Total_Sales", "sum"),
        Sales_Mean=("Total_Sales", "mean"),
    ).round(2)
    print("By Region:")
    print(by_region)

    by_category = df.groupby("Category").agg(
        Orders=("Total_Sales", "count"),
        Units=("Units_Sold", "sum"),
        Sales_Sum=("Total_Sales", "sum"),
        Sales_Mean=("Total_Sales", "mean"),
    ).round(2)
    print("\nBy Category:")
    print(by_category)

    by_both = df.groupby(["Region", "Category"])["Total_Sales"].agg(["sum", "mean", "count"]).round(2)
    print("\nBy Region and Category (Total_Sales):")
    print(by_both)

    # ---------------------------------------------------------------- 7
    banner("7. describe()")
    print(df[["Units_Sold", "Unit_Price", "Total_Sales", "Net_Sales"]].describe().round(2))
    print("\nCategorical columns:")
    print(df[["Region", "Category", "Product"]].describe())

    # ---------------------------------------------------------------- 8
    out_clean = os.path.join(BASE_DIR, "sales_cleaned.csv")
    df.to_csv(out_clean)
    by_region.to_csv(os.path.join(BASE_DIR, "sales_by_region.csv"))
    by_category.to_csv(os.path.join(BASE_DIR, "sales_by_category.csv"))
    print("\nSaved: sales_cleaned.csv, sales_by_region.csv, sales_by_category.csv")


if __name__ == "__main__":
    main()
