import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

st.set_page_config(
    page_title="Sales Data Analysis",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Interactive Sales Data Analysis Dashboard")
st.write("Analyze sales performance using Python, Pandas and Streamlit")

# =====================================
# 2. LOAD DATASET
# =====================================

try:
    df = pd.read_csv("sales_data.csv")
except FileNotFoundError:
    st.error("sales_data.csv file not found!")
    st.stop()

df.columns = df.columns.str.strip()

# =====================================
# 3. DATA CLEANING
# =====================================

required_columns = [
    "Order_ID",
    "Date",
    "Product",
    "Category",
    "Quantity",
    "Price",
    "City"
]

missing = [col for col in required_columns if col not in df.columns]

if missing:
    st.error(f"Missing columns: {missing}")
    st.write("Available columns:", df.columns.tolist())
    st.stop()

df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
df["Quantity"] = pd.to_numeric(df["Quantity"], errors="coerce")
df["Price"] = pd.to_numeric(df["Price"], errors="coerce")

df = df.dropna(subset=required_columns)

df["Sales"] = df["Quantity"] * df["Price"]
df["Profit"] = df["Sales"] * 0.20

if df.empty:
    st.error("No valid data available!")
    st.stop()

# =====================================
# 4. SIDEBAR FILTERS
# =====================================

st.sidebar.title("🔍 Dashboard Filters")

# City Filter
cities = sorted(df["City"].astype(str).unique())

selected_city = st.sidebar.multiselect(
    "Select City",
    cities,
    default=cities
)

# Category Filter
categories = sorted(df["Category"].astype(str).unique())

selected_category = st.sidebar.multiselect(
    "Select Category",
    categories,
    default=categories
)

# Product Filter
products = sorted(df["Product"].astype(str).unique())

selected_product = st.sidebar.multiselect(
    "Select Product",
    products,
    default=products
)

# Date Filter
min_date = df["Date"].min().date()
max_date = df["Date"].max().date()

selected_dates = st.sidebar.date_input(
    "Select Date Range",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date
)

# =====================================
# 5. APPLY FILTERS
# =====================================

filtered_df = df[
    (df["City"].astype(str).isin(selected_city)) &
    (df["Category"].astype(str).isin(selected_category)) &
    (df["Product"].astype(str).isin(selected_product))
].copy()

if len(selected_dates) == 2:
    start_date, end_date = selected_dates

    filtered_df = filtered_df[
        (filtered_df["Date"].dt.date >= start_date) &
        (filtered_df["Date"].dt.date <= end_date)
    ]

# =====================================
# 6. CHECK FILTERED DATA
# =====================================

if filtered_df.empty:
    st.warning("No data found for selected filters.")
    st.stop()

# =====================================
# 7. KPI ANALYSIS
# =====================================

total_sales = filtered_df["Sales"].sum()
total_profit = filtered_df["Profit"].sum()
total_orders = filtered_df["Order_ID"].nunique()
total_products = filtered_df["Product"].nunique()

st.subheader("📌 Business Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Sales", f"₹{total_sales:,.2f}")
col2.metric("Total Profit", f"₹{total_profit:,.2f}")
col3.metric("Total Orders", total_orders)
col4.metric("Total Products", total_products)

st.divider()

# =====================================
# 8. SALES BY PRODUCT
# =====================================

st.subheader("1. Sales By Product")

product_sales = (
    filtered_df.groupby("Product")["Sales"]
    .sum()
    .sort_values(ascending=False)
)

fig1, ax1 = plt.subplots(figsize=(9, 5))

product_sales.plot(kind="bar", ax=ax1)

ax1.set_title("Sales By Product")
ax1.set_xlabel("Product")
ax1.set_ylabel("Total Sales")

plt.tight_layout()
st.pyplot(fig1)
plt.close(fig1)

# =====================================
# 9. MONTHLY SALES
# =====================================

st.subheader("2. Monthly Sales Analysis")

filtered_df["Month"] = filtered_df["Date"].dt.to_period("M")

monthly_sales = (
    filtered_df.groupby("Month")["Sales"]
    .sum()
    .sort_index()
)

fig2, ax2 = plt.subplots(figsize=(10, 5))

monthly_sales.plot(kind="bar", ax=ax2)

ax2.set_title("Monthly Sales Analysis")
ax2.set_xlabel("Month")
ax2.set_ylabel("Total Sales")
ax2.tick_params(axis="x", rotation=45)

plt.tight_layout()
st.pyplot(fig2)
plt.close(fig2)

# =====================================
# 10. SALES BY CATEGORY
# =====================================

st.subheader("3. Sales By Category")

category_sales = filtered_df.groupby("Category")["Sales"].sum()

fig3, ax3 = plt.subplots(figsize=(8, 5))

category_sales.plot(kind="pie", autopct="%1.1f%%", ax=ax3)

ax3.set_ylabel("")
ax3.set_title("Category Wise Sales")

plt.tight_layout()
st.pyplot(fig3)
plt.close(fig3)

# =====================================
# 11. PROFIT BY PRODUCT
# =====================================

st.subheader("4. Profit By Product")

product_profit = filtered_df.groupby("Product")["Profit"].sum()

fig4, ax4 = plt.subplots(figsize=(9, 5))

product_profit.plot(kind="bar", ax=ax4)

ax4.set_title("Profit By Product")
ax4.set_xlabel("Product")
ax4.set_ylabel("Total Profit")

plt.tight_layout()
st.pyplot(fig4)
plt.close(fig4)

# =====================================
# 12. CITY WISE SALES
# =====================================

st.subheader("5. City Wise Sales")

city_sales = filtered_df.groupby("City")["Sales"].sum()

fig5, ax5 = plt.subplots(figsize=(9, 5))

city_sales.plot(kind="bar", ax=ax5)

ax5.set_title("City Wise Sales")
ax5.set_xlabel("City")
ax5.set_ylabel("Total Sales")

plt.tight_layout()
st.pyplot(fig5)
plt.close(fig5)

# =====================================
# 13. TOP 5 PRODUCTS
# =====================================

st.subheader("6. Top 5 Selling Products")

top_products = (
    filtered_df.groupby("Product")["Sales"]
    .sum()
    .sort_values(ascending=False)
    .head(5)
)

st.dataframe(
    top_products.reset_index(),
    use_container_width=True
)

# =====================================
# 14. BUSINESS INSIGHTS
# =====================================

st.subheader("💡 Business Insights")

best_product = product_sales.idxmax()
best_city = city_sales.idxmax()
best_month = monthly_sales.idxmax()

st.write(f"🏆 Best Selling Product: {best_product}")
st.write(f"🏙️ Top Performing City: {best_city}")
st.write(f"📅 Best Sales Month: {best_month}")
st.write(f"💰 Total Revenue: ₹{total_sales:,.2f}")
st.write(f"📈 Estimated Profit: ₹{total_profit:,.2f}")

# =====================================
# 15. DOWNLOAD REPORT
# =====================================

st.subheader("📥 Download Sales Report")

csv_data = filtered_df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download CSV Report",
    data=csv_data,
    file_name="sales_analysis_report.csv",
    mime="text/csv"
)

# =====================================
# 16. FINAL DATASET
# =====================================

st.subheader("Complete Filtered Dataset")

st.dataframe(
    filtered_df,
    use_container_width=True
)

st.success("Interactive Sales Dashboard Completed Successfully!")
