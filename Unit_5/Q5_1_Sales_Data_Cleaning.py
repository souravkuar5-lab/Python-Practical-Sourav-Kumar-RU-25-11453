# Name: Sourav Kumar | Roll No: RU-25-11453 | Unit: 5 | Question: 5.1
# End-to-End Sales Data Cleaning & Aggregation

import pandas as pd
import numpy as np

def main():
    data = [
        [1001, "2026-12-01", "North", "Electronics", "Mouse", 2, 500],
        [1002, "2026-12-02", "South", "Books", "Python Book", 3, 400],
        [1003, "2026-12-03", "East", "Electronics", "Keyboard", 1, 1200],
        [1004, "2026-12-04", "West", "Home", "Lamp", 2, 750],
        [1005, "2026-12-05", "North", "Books", "DSA Book", 4, 350],
        [1006, "2026-12-06", "South", "Home", "Bottle", 5, 200],
        [1007, "2026-12-07", "East", "Books", "Java Book", np.nan, 450],
        [1008, "2026-12-08", "West", "Electronics", "Headphones", 2, np.nan],
        [1009, "2026-12-09", "North", "Home", "Clock", 1, 600],
        [1010, "2026-12-10", "South", "Electronics", "Webcam", 2, 900],
        [1011, "2026-12-11", "East", "Home", "Chair", 1, 2500],
        [1012, "2026-12-12", "West", "Books", "AI Book", 3, 550],
        [1013, "2026-12-13", "North", "Electronics", "USB", 6, 150],
        [1014, "2026-12-14", "South", "Home", "Mat", 2, 300],
        [1015, "2026-12-15", "East", "Books", "ML Book", 2, 650],
        [1015, "2026-12-15", "East", "Books", "ML Book", 2, 650],
        [1002, "2026-12-02", "South", "Books", "Python Book", 3, 400]
    ]
    columns = ["Order_ID", "Date", "Region", "Category", "Product", "Units_Sold", "Unit_Price"]
    df = pd.DataFrame(data, columns=columns)
    print("Original records:", len(df))
    df = df.drop_duplicates().copy()
    df["Units_Sold"] = df["Units_Sold"].fillna(df["Units_Sold"].median())
    df["Unit_Price"] = df["Unit_Price"].fillna(df["Unit_Price"].median())
    # Series arithmetic keeps the row index aligned.
    units = df["Units_Sold"]
    prices = df["Unit_Price"]
    df["Total_Sales"] = units.mul(prices)
    print("\\nCleaned DataFrame:\\n", df.to_string(index=False))
    print("\\nRows selected with loc (North):\\n", df.loc[df["Region"] == "North"].to_string(index=False))
    print("\\nFirst five rows with iloc:\\n", df.iloc[:5].to_string(index=False))
    print("\\nGrouped by Region:\\n", df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"]))
    print("\\nGrouped by Category:\\n", df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"]))
    print("\\nDescribe:\\n", df.describe(include="all").to_string())
    df.to_csv("cleaned_sales.csv", index=False)
    print("\\nSaved cleaned_sales.csv")

if __name__ == "__main__":
    main()
