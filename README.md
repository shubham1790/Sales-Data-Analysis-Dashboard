# Sales Data Analysis Dashboard

A beginner-friendly portfolio project using Python, SQL (SQLite), Excel, and Power BI.

## Project contents
- `data/sales_data.csv` — sample transaction dataset (synthetic data)
- `app.py` — interactive Streamlit dashboard with filters and charts
- `analysis.py` — data cleaning, KPI analysis, and Excel report export
- `sql/sales_queries.sql` — SQL queries for business analysis
- `requirements.txt` — Python dependencies

## Run on Windows 10/11

1. Install Python 3.10 or newer from https://www.python.org/downloads/
   During installation, tick **Add Python to PATH**.
2. Extract this ZIP file.
3. Open the extracted `Sales_Data_Analysis_Project` folder.
4. Click the folder address bar, type `cmd`, and press Enter.
5. Create a virtual environment:
   `py -m venv .venv`
6. Activate it:
   `.venv\Scripts\activate`
7. Install packages:
   `python -m pip install -r requirements.txt`
8. Generate the Excel report:
   `python analysis.py`
9. Start the dashboard:
   `python -m streamlit run app.py`
10. Your browser should open. If it does not, visit:
    `http://localhost:8501`

To stop the dashboard, return to Command Prompt and press `Ctrl+C`.

## SQL practice
When the dashboard runs for the first time, it creates `data/sales.db` and a table named `sales`.
Open the database using DB Browser for SQLite or another SQLite client, then run queries from `sql/sales_queries.sql`.

## Power BI
1. Open Power BI Desktop.
2. Select **Get data > Text/CSV** and select `data/sales_data.csv`.
3. Select **Transform Data** to inspect data types and clean if required.
4. Select **Close & Apply**.
5. Create measures:
   - Total Revenue = SUM(sales_data[Revenue])
   - Total Profit = SUM(sales_data[Profit])
   - Total Orders = DISTINCTCOUNT(sales_data[Order_ID])
   - Profit Margin % = DIVIDE([Total Profit], [Total Revenue], 0)
6. Add Card visuals for the measures, a line chart for monthly revenue, and bar charts for region and product revenue.
7. Add slicers for Region, Category, and Order_Date.

Note: The dataset is synthetic and intended for practice. Do not describe it as real company data.
