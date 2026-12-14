import streamlit as st
import pandas as pd
import sqlite3
from pathlib import Path

st.set_page_config(page_title="Sales Analytics Dashboard", page_icon="📊", layout="wide")
ROOT = Path(__file__).parent
DATA = ROOT / "data" / "sales_data.csv"
DB = ROOT / "data" / "sales.db"

@st.cache_data
def load_data():
    data = pd.read_csv(DATA, parse_dates=["Order_Date"])
    data = data.drop_duplicates()
    data = data.dropna(subset=["Order_ID", "Order_Date", "Revenue", "Profit"])
    return data

df = load_data()
st.title("📊 Sales Data Analysis Dashboard")
st.caption("Explore revenue, profit, products, regions, and monthly sales performance.")

# Create SQLite database for SQL practice
with sqlite3.connect(DB) as conn:
    df.to_sql("sales", conn, if_exists="replace", index=False)

st.sidebar.header("Dashboard Filters")
regions = st.sidebar.multiselect("Region", sorted(df["Region"].unique()), default=sorted(df["Region"].unique()))
categories = st.sidebar.multiselect("Category", sorted(df["Category"].unique()), default=sorted(df["Category"].unique()))
min_date, max_date = df["Order_Date"].min().date(), df["Order_Date"].max().date()
date_range = st.sidebar.date_input("Order date range", value=(min_date, max_date), min_value=min_date, max_value=max_date)

filtered = df[df["Region"].isin(regions) & df["Category"].isin(categories)].copy()
if isinstance(date_range, (tuple, list)) and len(date_range) == 2:
    filtered = filtered[(filtered["Order_Date"].dt.date >= date_range[0]) & (filtered["Order_Date"].dt.date <= date_range[1])]

if filtered.empty:
    st.warning("No records match the selected filters.")
    st.stop()

revenue = filtered["Revenue"].sum()
profit = filtered["Profit"].sum()
orders = filtered["Order_ID"].nunique()
margin = (profit / revenue * 100) if revenue else 0

c1,c2,c3,c4 = st.columns(4)
c1.metric("Total Revenue", f"₹{revenue:,.0f}")
c2.metric("Total Profit", f"₹{profit:,.0f}")
c3.metric("Total Orders", f"{orders:,}")
c4.metric("Profit Margin", f"{margin:.1f}%")

left,right = st.columns(2)
with left:
    st.subheader("Monthly Revenue")
    monthly = filtered.assign(Month=filtered["Order_Date"].dt.to_period("M").astype(str)).groupby("Month", as_index=False)["Revenue"].sum()
    st.line_chart(monthly.set_index("Month"))
with right:
    st.subheader("Revenue by Region")
    regional = filtered.groupby("Region")["Revenue"].sum().sort_values(ascending=False)
    st.bar_chart(regional)

left,right = st.columns(2)
with left:
    st.subheader("Revenue by Product")
    product = filtered.groupby("Product")["Revenue"].sum().sort_values(ascending=False)
    st.bar_chart(product)
with right:
    st.subheader("Profit by Category")
    category = filtered.groupby("Category")["Profit"].sum().sort_values(ascending=False)
    st.bar_chart(category)

st.subheader("Top 10 Products by Revenue")
top_products = filtered.groupby("Product", as_index=False).agg(Revenue=("Revenue","sum"), Profit=("Profit","sum")).sort_values("Revenue", ascending=False).head(10)
st.dataframe(top_products, use_container_width=True, hide_index=True)

st.subheader("Filtered Sales Records")
st.dataframe(filtered.sort_values("Order_Date", ascending=False), use_container_width=True, hide_index=True)
st.download_button("Download filtered data as CSV", filtered.to_csv(index=False).encode("utf-8"), "filtered_sales_data.csv", "text/csv")

st.info("Sample portfolio dataset: generated synthetic transactions for learning and demonstration. Replace it with real, authorized data for business use.")
