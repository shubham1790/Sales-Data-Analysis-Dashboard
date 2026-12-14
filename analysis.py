import pandas as pd
from pathlib import Path

ROOT = Path(__file__).parent
df = pd.read_csv(ROOT / "data" / "sales_data.csv", parse_dates=["Order_Date"])
df = df.drop_duplicates().dropna()
df["Month"] = df["Order_Date"].dt.to_period("M").astype(str)

summary = {
    "Total Revenue": df["Revenue"].sum(),
    "Total Profit": df["Profit"].sum(),
    "Total Orders": df["Order_ID"].nunique(),
    "Unique Customers": df["Customer_ID"].nunique(),
    "Average Order Value": df.groupby("Order_ID")["Revenue"].sum().mean()
}
print("\\nSALES SUMMARY")
for key, value in summary.items():
    print(f"{key}: {value:,.2f}")

print("\\nREVENUE BY REGION")
print(df.groupby("Region")["Revenue"].sum().sort_values(ascending=False))

print("\\nTOP 10 PRODUCTS")
print(df.groupby("Product")["Revenue"].sum().sort_values(ascending=False).head(10))

# Export cleaned data and summary for Excel
with pd.ExcelWriter(ROOT / "sales_analysis_report.xlsx", engine="openpyxl") as writer:
    df.to_excel(writer, sheet_name="Cleaned Sales", index=False)
    pd.DataFrame(list(summary.items()), columns=["Metric","Value"]).to_excel(writer, sheet_name="KPI Summary", index=False)
    df.groupby("Region", as_index=False).agg(Revenue=("Revenue","sum"), Profit=("Profit","sum")).to_excel(writer, sheet_name="Region Analysis", index=False)
    df.groupby("Category", as_index=False).agg(Revenue=("Revenue","sum"), Profit=("Profit","sum")).to_excel(writer, sheet_name="Category Analysis", index=False)

print("\\nExcel report created: sales_analysis_report.xlsx")
