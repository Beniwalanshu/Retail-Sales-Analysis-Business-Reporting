import os
import pandas as pd

# 1. Load & Validate Sales Dataset
df = pd.read_csv("data/retail_sales_raw_data.csv")
df["Order_Date"] = pd.to_datetime(df["Order_Date"])
df["Ship_Date"] = pd.to_datetime(df["Ship_Date"])
df["Delivery_Days"] = (df["Ship_Date"] - df["Order_Date"]).dt.days

print("=== EXECUTIVE SALES & PROFITABILITY SUMMARY ===")
total_sales = df["Net_Sales_INR"].sum()
total_profit = df["Profit_INR"].sum()
overall_margin = (total_profit / total_sales) * 100
print(f"Total Orders      : {len(df):,}")
print(f"Total Net Sales   : ₹{total_sales:,.2f}")
print(f"Total Net Profit  : ₹{total_profit:,.2f}")
print(f"Overall Margin    : {overall_margin:.2f}%")
print(f"Avg Delivery Time : {df['Delivery_Days'].mean():.1f} days")

# 2. Category Performance
print("\n=== CATEGORY PERFORMANCE ===")
cat_summary = df.groupby("Category").agg(
    Orders=("Order_ID", "count"),
    Net_Sales=("Net_Sales_INR", "sum"),
    Net_Profit=("Profit_INR", "sum"),
    Avg_Discount=("Discount_Pct", "mean")
)
cat_summary["Margin_Pct"] = (cat_summary["Net_Profit"] / cat_summary["Net_Sales"]) * 100
print(cat_summary.sort_values("Net_Sales", ascending=False).round(2))

# 3. Regional Performance
print("\n=== REGIONAL PERFORMANCE ===")
reg_summary = df.groupby("Region").agg(
    Orders=("Order_ID", "count"),
    Net_Sales=("Net_Sales_INR", "sum"),
    Net_Profit=("Profit_INR", "sum")
).sort_values("Net_Sales", ascending=False)
print(reg_summary.round(2))

# 4. Top Performing Sales Representatives
print("\n=== TOP 5 SALES REPRESENTATIVES ===")
rep_summary = df.groupby(["Sales_Rep", "Region"]).agg(
    Deals_Closed=("Order_ID", "count"),
    Total_Sales=("Net_Sales_INR", "sum"),
    Total_Profit=("Profit_INR", "sum")
).sort_values("Total_Sales", ascending=False).head(5)
print(rep_summary.round(2))

# 5. Export Summary Report CSV
os.makedirs("reports", exist_ok=True)
rep_summary.reset_index().to_csv("reports/top_sales_reps_summary.csv", index=False)
print("\nSaved summary table to reports/top_sales_reps_summary.csv")
